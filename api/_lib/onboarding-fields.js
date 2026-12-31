// GHL contact custom field IDs for the contractor onboarding flow.
// Created 2026-06-02 against location XIA5AmegWaylDoPVe3r8.
// Mirrors the style of ghl-fields.js (SCREAMING_SNAKE constants).
//
// All of these are simple TEXT fields. Boolean-ish flags store the string
// "yes" when true and are left blank otherwise. SSN/EIN itself is NEVER
// stored here — only the ssn_ein_verified flag. The raw number lives only
// inside the W-9 PDF in the (admin-restricted) Shared Drive.

// ── Onboarding state flags (TEXT, "yes" = done) ────────────────────────────
export const CONTACT_ONBOARDING_W9_DONE = "YWi32AUFWkbgqQqAGqL6";
export const CONTACT_ONBOARDING_AGREEMENT_DONE = "zdzXJQFiEMiPU3ODlCrx";
export const CONTACT_ONBOARDING_CHECKLIST_DONE = "dRuXeY0Pjy3S1iGZB5rU";
export const CONTACT_ONBOARDING_COMPLETE = "KOhD0wihh05dK1MqAQ48";
export const CONTACT_SSN_EIN_VERIFIED = "j9zAdrMNrOTOf23bTtwS";

// COI fields are resolved at runtime by field key (see onboarding-coi-fields.js)
// so a fresh GHL location can create them without a code change. Optional env
// overrides exist if the IDs are already known:
//   GHL_FIELD_ONBOARDING_COI_DONE
//   GHL_FIELD_COI_DRIVE_LINK
//   GHL_FIELD_COI_INSURER_NAME
//   GHL_FIELD_COI_POLICY_EXPIRATION
//   GHL_FIELD_COI_VERIFIED
export const COI_FIELD_SPECS = [
  {
    slot: "done",
    name: "Onboarding COI Done",
    fieldKey: "onboarding_coi_done",
    env: "GHL_FIELD_ONBOARDING_COI_DONE",
  },
  {
    slot: "driveLink",
    name: "COI Drive Link",
    fieldKey: "coi_drive_link",
    env: "GHL_FIELD_COI_DRIVE_LINK",
  },
  {
    slot: "insurer",
    name: "COI Insurer Name",
    fieldKey: "coi_insurer_name",
    env: "GHL_FIELD_COI_INSURER_NAME",
  },
  {
    slot: "expiration",
    name: "COI Policy Expiration",
    fieldKey: "coi_policy_expiration",
    env: "GHL_FIELD_COI_POLICY_EXPIRATION",
  },
  {
    slot: "verified",
    name: "COI Verified",
    fieldKey: "coi_verified",
    env: "GHL_FIELD_COI_VERIFIED",
  },
];

// ── Drive links (TEXT, webViewLink) ────────────────────────────────────────
export const CONTACT_W9_DRIVE_LINK = "qrCUwCMdiin1J6BR4Jei";
export const CONTACT_AGREEMENT_DRIVE_LINK = "Gj2tlATMn2pmeuX7cCqT";
export const CONTACT_RESUME_DRIVE_LINK = "TZ7iFW0hZ65F2A1E9KFw";

// ── Token revocation nonce (TEXT) ──────────────────────────────────────────
// Bumped each time an onboarding token is minted (admin invite OR OTP verify).
// The signed token embeds the nonce value at mint time; verify re-fetches the
// contact and requires a match, so minting a new token invalidates older ones.
export const CONTACT_ONBOARDING_TOKEN_NONCE = "X0t2n66xJMUc4gT92YUT";

// ── One-time code for self-serve onboarding (TEXT) ─────────────────────────
// Stores "hash:expiryEpoch:attempts" — see otp.js. The raw code is never
// stored; only a salted hash.
export const CONTACT_ONBOARDING_OTP = "KvL4HMzezoopDRDd5itD";

// ── Tags ───────────────────────────────────────────────────────────────────
// Set when a provider is added in Booking Koala (via provider-sync). Gates who
// is allowed to request an onboarding code.
export const TAG_ONBOARDING_ELIGIBLE = "onboarding:eligible";

// Truthy when a flag field holds an affirmative value.
export function isYes(value) {
  if (value === null || value === undefined) return false;
  const s = String(value).trim().toLowerCase();
  return s === "yes" || s === "true" || s === "1" || s === "done";
}

// Read a custom field value off a GHL contact object by field id.
// GHL returns contact.customFields as [{ id, value }] on GET but the same
// array may use { id, field_value } in other shapes — handle both.
export function readContactField(contact, fieldId) {
  const arr = contact?.customFields || contact?.customField || [];
  if (!Array.isArray(arr)) return null;
  const hit = arr.find((f) => f && (f.id === fieldId || f.key === fieldId));
  if (!hit) return null;
  const v = hit.value ?? hit.field_value ?? hit.fieldValue;
  return v === undefined ? null : v;
}

// Match a custom field by GHL fieldKey ("contact.foo" or "foo") or by name.
export function readContactFieldByKey(contact, fieldKey) {
  if (!fieldKey) return null;
  const arr = contact?.customFields || contact?.customField || [];
  if (!Array.isArray(arr)) return null;
  const want = String(fieldKey).replace(/^contact\./, "");
  const hit = arr.find((f) => {
    if (!f) return false;
    const key = String(f.key || f.fieldKey || "").replace(/^contact\./, "");
    return key === want || f.id === fieldKey;
  });
  if (!hit) return null;
  const v = hit.value ?? hit.field_value ?? hit.fieldValue;
  return v === undefined ? null : v;
}

export function contactHasCoiOnFile(contact, fieldIds = {}) {
  if (fieldIds.done && isYes(readContactField(contact, fieldIds.done))) return true;
  return isYes(readContactFieldByKey(contact, "onboarding_coi_done"));
}

export function missingOnboardingTasks(contact, { coiDone } = {}) {
  const missing = [];
  if (!isYes(readContactField(contact, CONTACT_ONBOARDING_W9_DONE))) missing.push("w9");
  const coi =
    typeof coiDone === "boolean" ? coiDone : contactHasCoiOnFile(contact);
  if (!coi) missing.push("coi");
  if (!isYes(readContactField(contact, CONTACT_ONBOARDING_AGREEMENT_DONE))) {
    missing.push("agreement");
  }
  if (!isYes(readContactField(contact, CONTACT_ONBOARDING_CHECKLIST_DONE))) {
    missing.push("checklist");
  }
  return missing;
}
