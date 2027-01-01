// Certificate of insurance task endpoint.
//
// POST { t, fileBase64, fileType, insurerName, expirationDate }
// Validates the upload the same way a W-9 photo/PDF is validated, optionally
// runs a Claude vision check that the file looks like a COI, stores it in
// Drive, and records the done flag + Drive link + insurer + expiration on
// the GHL contact (the same record that already shows W-9 status).

import { ghl } from "../_lib/ghl.js";
import { uploadToDrive } from "../_lib/drive.js";
import { verifyCoiDocument } from "../_lib/anthropic-vision.js";
import { completeIfDone } from "../_lib/onboarding-complete.js";
import {
  authContact,
  authErrorResponse,
  setOnboardCors,
} from "../_lib/onboard-auth.js";
import { validateCoiUpload } from "../_lib/coi-upload.js";
import { resolveCoiFieldIds } from "../_lib/onboarding-coi-fields.js";
import { contactHasCoiOnFile } from "../_lib/onboarding-fields.js";

export const config = { runtime: "nodejs", maxDuration: 30 };

export default async function handler(req, res) {
  setOnboardCors(res);
  if (req.method === "OPTIONS") return res.status(204).end();
  if (req.method !== "POST") {
    return res.status(405).json({ error: "Method not allowed" });
  }

  let body = req.body;
  if (typeof body === "string") {
    try {
      body = JSON.parse(body);
    } catch {
      return res.status(400).json({ error: "Invalid JSON" });
    }
  }
  body = body || {};

  let contact, contactId;
  try {
    ({ contact, contactId } = await authContact(String(body.t || "")));
  } catch (e) {
    const { status, body: b } = authErrorResponse(e);
    return res.status(status).json(b);
  }

  let fieldIds;
  try {
    fieldIds = await resolveCoiFieldIds();
  } catch (e) {
    return res.status(502).json({
      error: "We couldn't save your certificate of insurance right now. Please try again shortly.",
    });
  }

  if (contactHasCoiOnFile(contact, fieldIds)) {
    return res.status(200).json({ ok: true, alreadyDone: true });
  }

  const checked = validateCoiUpload(body);
  if (!checked.ok) {
    return res.status(checked.status).json({ error: checked.error });
  }

  const fullName =
    [contact.firstName, contact.lastName].filter(Boolean).join(" ") ||
    contact.email ||
    contactId;
  const fileBaseName = fullName.replace(/[^\w.\-]+/g, "_").replace(/_+/g, "_");

  let bytes;
  try {
    bytes = Buffer.from(checked.base64, "base64");
  } catch {
    return res.status(400).json({ error: "Could not read the uploaded file." });
  }

  const out = { ok: true };
  let verified = "";
  const check = await verifyCoiDocument(bytes, checked.mimeType);
  if (check.ok) {
    if (!check.isCoi) {
      return res.status(422).json({
        error:
          "We couldn't confirm that file is a certificate of insurance. Please upload a current COI (PDF or photo) and try again.",
      });
    }
    verified = "yes";
  } else {
    verified = "manual-review";
    out.verifyWarning = check.error;
  }

  const ext = checked.mimeType.includes("pdf")
    ? "pdf"
    : checked.mimeType.split("/")[1] || "bin";
  const up = await uploadToDrive({
    folderId: process.env.GDRIVE_COI_FOLDER_ID,
    name: `${fileBaseName}_COI.${ext}`,
    mimeType: checked.mimeType,
    bytes,
  });
  if (!up.webViewLink) {
    return res.status(502).json({
      error:
        "We couldn't save your certificate of insurance right now. Please try again shortly.",
    });
  }

  const customFields = [
    { id: fieldIds.done, field_value: "yes" },
    { id: fieldIds.driveLink, field_value: up.webViewLink },
    { id: fieldIds.insurer, field_value: checked.insurerName },
    { id: fieldIds.expiration, field_value: checked.expiration },
    { id: fieldIds.verified, field_value: verified },
  ];
  try {
    await ghl({ method: "PUT", path: `/contacts/${contactId}`, body: { customFields } });
  } catch (e) {
    return res
      .status(502)
      .json({ error: "Could not record your certificate of insurance. Please try again." });
  }

  const done = await completeIfDone(contactId);
  out.completed = done.status === "completed";
  return res.status(200).json(out);
}
