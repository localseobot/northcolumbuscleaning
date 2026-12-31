// Owner copy of website form leads.
//
// North Columbus Cleaning now runs its own jobs. Form and phone leads are
// recorded in GHL for the owner; nothing is emailed or texted to the former
// lead buyer, even if BUYER_EMAIL / BUYER_PHONE are still set in Vercel.
//
// The owner (OWNER_EMAIL) gets a copy of every website form lead so they can
// see what came in without opening the dashboard. Phone leads aren't copied:
// the call itself is the notice.
//
// Nothing here is allowed to fail the capture that triggered it. If Resend is
// down, the lead is still recorded — we return the errors so they show up in
// the function logs instead of losing the lead.

import { sendEmail } from "./resend.js";
import { buildLeadAlert } from "./email-templates/lead-alert.js";
import { signBuyerToken } from "./buyer-token.js";

function siteBase() {
  return (process.env.SITE_BASE_URL || "https://www.northcolumbuscleaning.com").replace(/\/$/, "");
}

/** Standing dashboard link. Safe to embed — it's a signed credential. */
export function dashboardUrl() {
  try {
    return `${siteBase()}/dashboard?t=${signBuyerToken()}`;
  } catch {
    // No signing secret configured yet — link out to the bare page rather than
    // blocking the alert. They'll be asked for their link when they land.
    return `${siteBase()}/dashboard`;
  }
}

/**
 * Where the owner's copy of each website form lead goes. None when
 * OWNER_EMAIL is unset.
 */
export function ownerCopyEmail(env = process.env) {
  const owner = String(env.OWNER_EMAIL || "").trim();
  if (!owner.includes("@")) return null;
  return owner;
}

const BUYER_DISABLED = { skipped: true, reason: "buyer delivery disabled" };

/**
 * Copy website leads to the owner. Never emails or texts the former buyer.
 *
 * @param {object} lead  Same shape recordLead() was given, plus `billable`
 * @returns {Promise<{sms: object, email: object, ownerCopy: object}>}
 */
export async function deliverLead(lead) {
  const url = dashboardUrl();
  const out = { sms: { ...BUYER_DISABLED }, email: { ...BUYER_DISABLED }, ownerCopy: { skipped: true } };

  // Phone leads aren't copied: the call itself is the notice.
  const ownerTo = lead.channel === "web" ? ownerCopyEmail() : null;
  if (!ownerTo) return out;

  const { subject, html } = buildLeadAlert({
    ...lead,
    dashboardUrl: url,
    copyNote: "Your copy.",
  });
  try {
    out.ownerCopy = await sendEmail({
      to: ownerTo,
      subject: `Copy: ${subject}`,
      html,
      tags: ["lead-alert-owner-copy"],
    });
  } catch (e) {
    out.ownerCopy = { error: e.message };
  }
  return out;
}
