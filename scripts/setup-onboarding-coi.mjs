// Create the GHL contact custom fields used by the certificate-of-insurance
// onboarding step. Safe to re-run: existing fields (matched by key or name)
// are left alone.
//
//   GHL_PIT=... GHL_LOCATION_ID=... node scripts/setup-onboarding-coi.mjs
//
// Then set GDRIVE_COI_FOLDER_ID in Vercel to the Shared Drive "COIs" folder.

import { COI_FIELD_SPECS } from "../api/_lib/onboarding-fields.js";

const BASE = process.env.GHL_BASE_URL || "https://services.leadconnectorhq.com";
const token = process.env.GHL_PIT;
const locationId = process.env.GHL_LOCATION_ID;

if (!token || !locationId) {
  console.error("Set GHL_PIT and GHL_LOCATION_ID before running this script.");
  process.exit(1);
}

async function ghl(method, path, body) {
  const res = await fetch(BASE + path, {
    method,
    headers: {
      Authorization: `Bearer ${token}`,
      Version: "2021-07-28",
      Accept: "application/json",
      ...(body ? { "Content-Type": "application/json" } : {}),
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  let parsed;
  try {
    parsed = text ? JSON.parse(text) : null;
  } catch {
    parsed = text;
  }
  if (!res.ok) {
    throw new Error(
      `GHL ${method} ${path} -> ${res.status}: ${
        typeof parsed === "string" ? parsed : JSON.stringify(parsed)
      }`,
    );
  }
  return parsed;
}

function normalizeKey(value) {
  return String(value || "")
    .trim()
    .toLowerCase()
    .replace(/^contact\./, "");
}

const listed = await ghl(
  "GET",
  `/locations/${locationId}/customFields?model=contact`,
);
const existing = listed?.customFields || listed?.fields || [];

for (const spec of COI_FIELD_SPECS) {
  const hit = existing.find((f) => {
    const key = normalizeKey(f.fieldKey || f.key);
    const name = String(f.name || "")
      .trim()
      .toLowerCase();
    return key === spec.fieldKey || name === spec.name.toLowerCase();
  });
  if (hit?.id) {
    console.log(`exists  ${spec.fieldKey}  ${hit.id}`);
    continue;
  }
  const created = await ghl("POST", `/locations/${locationId}/customFields`, {
    name: spec.name,
    dataType: "TEXT",
    model: "contact",
    fieldKey: spec.fieldKey,
  });
  const field = created?.customField || created;
  console.log(`created ${spec.fieldKey}  ${field?.id || "(no id returned)"}`);
}

console.log("\nSet GDRIVE_COI_FOLDER_ID to the Shared Drive COIs folder, then redeploy.");
