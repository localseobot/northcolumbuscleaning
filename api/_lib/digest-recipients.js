// Who gets the Monday weekly lead digest.
//
// Default recipients (no DIGEST_EMAILS needed):
//   OWNER_EMAIL   Owner / ops copy. Documented go-live: devyn@localseobot.com
//                 Falls back to RESEND_BCC_OPS if OWNER_EMAIL is unset.
//
// The former lead buyer is never a digest recipient, even if BUYER_EMAIL is
// still set or listed in DIGEST_EMAILS.
//
// Optional:
//   DIGEST_EMAILS Comma-separated override. When set, this list is used
//                 instead of OWNER_EMAIL. Roles are still inferred when an
//                 address matches OWNER_EMAIL.
//
// Addresses are de-duplicated case-insensitively. Each recipient is sent
// as To: so Resend delivers a real inbox copy.

import { isBuyerEmail } from "./buyer.js";

function trimEmail(value) {
  return String(value || "").trim();
}

function normalizeEmail(value) {
  return trimEmail(value).toLowerCase();
}

export function parseEmailList(raw) {
  return String(raw || "")
    .split(/[,;]+/)
    .map((part) => trimEmail(part))
    .filter((part) => part.includes("@"));
}

/**
 * @param {NodeJS.ProcessEnv} [env]
 * @returns {{ email: string, role: "owner" | "digest" }[]}
 */
export function resolveDigestRecipients(env = process.env) {
  const owner = trimEmail(env.OWNER_EMAIL || env.RESEND_BCC_OPS);
  const override = parseEmailList(env.DIGEST_EMAILS);
  const seen = new Set();
  const recipients = [];

  function add(email, role) {
    const key = normalizeEmail(email);
    if (!key || seen.has(key)) return;
    if (isBuyerEmail(email, env)) return;
    seen.add(key);
    recipients.push({ email: trimEmail(email), role });
  }

  function roleFor(email) {
    const key = normalizeEmail(email);
    if (owner && key === normalizeEmail(owner)) return "owner";
    return "digest";
  }

  if (override.length) {
    for (const email of override) add(email, roleFor(email));
    return recipients;
  }

  if (owner) add(owner, "owner");
  return recipients;
}

export function digestSubject({ role, weekCount, mtdLabel }) {
  const count = Number(weekCount) || 0;
  if (role === "buyer") {
    return `Your North Columbus Cleaning leads this week · ${count} delivered`;
  }
  return `Lead week: ${count} delivered${mtdLabel ? ` · ${mtdLabel} MTD` : ""}`;
}
