// Resolve GHL contact custom-field IDs for the certificate-of-insurance step.
//
// Unlike the original onboarding fields (hardcoded IDs created 2026-06-02),
// these fields are looked up by fieldKey so deploy only requires creating
// them in GHL — or running scripts/setup-onboarding-coi.mjs. Optional env
// vars skip the lookup when the IDs are already known.

import { ghl } from "./ghl.js";
import { COI_FIELD_SPECS } from "./onboarding-fields.js";

let cache = null;

function normalizeKey(value) {
  return String(value || "")
    .trim()
    .toLowerCase()
    .replace(/^contact\./, "");
}

function idsFromEnv() {
  const ids = {};
  for (const spec of COI_FIELD_SPECS) {
    const v = String(process.env[spec.env] || "").trim();
    if (v) ids[spec.slot] = v;
  }
  return ids;
}

function matchField(fields, spec) {
  const wantKey = normalizeKey(spec.fieldKey);
  const wantName = spec.name.trim().toLowerCase();
  return fields.find((f) => {
    if (!f) return false;
    const key = normalizeKey(f.fieldKey || f.key);
    const name = String(f.name || "")
      .trim()
      .toLowerCase();
    return key === wantKey || name === wantName;
  });
}

/**
 * @returns {Promise<{done: string, driveLink: string, insurer: string, expiration: string, verified: string}>}
 */
export async function resolveCoiFieldIds() {
  if (cache) return cache;

  const ids = idsFromEnv();
  const missing = COI_FIELD_SPECS.filter((spec) => !ids[spec.slot]);
  if (missing.length === 0) {
    cache = ids;
    return cache;
  }

  const locationId = process.env.GHL_LOCATION_ID;
  if (!locationId) {
    const err = new Error("GHL_LOCATION_ID is not set");
    err.code = "coi-fields";
    throw err;
  }

  const resp = await ghl({
    method: "GET",
    path: `/locations/${locationId}/customFields`,
    query: { model: "contact" },
  });
  const fields = resp?.customFields || resp?.fields || [];
  for (const spec of missing) {
    const hit = matchField(fields, spec);
    if (hit?.id) ids[spec.slot] = hit.id;
  }

  const stillMissing = COI_FIELD_SPECS.filter((spec) => !ids[spec.slot]).map(
    (spec) => spec.fieldKey,
  );
  if (stillMissing.length) {
    const err = new Error(
      `COI custom fields are not configured: ${stillMissing.join(", ")}`,
    );
    err.code = "coi-fields";
    err.missing = stillMissing;
    throw err;
  }

  cache = ids;
  return cache;
}

export function resetCoiFieldIdCache() {
  cache = null;
}
