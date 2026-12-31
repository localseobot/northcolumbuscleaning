// Mint the dashboard link. send=1 no longer emails the former lead buyer.
//
// GET  /api/admin/buyer-link?token=ADMIN_TOKEN           → returns the link
// GET  /api/admin/buyer-link?token=ADMIN_TOKEN&send=1    → does not email anyone
//
// This is the only place buyer links are created. To revoke every link that
// has ever been issued, change BUYER_ACCESS_NONCE in Vercel and mint a new one.

import { signBuyerToken, currentNonce } from "../_lib/buyer-token.js";
import { getBuyer } from "../_lib/buyer.js";

export const config = { runtime: "nodejs" };

function isAuthorized(req) {
  const token = req.query?.token || req.headers["x-admin-token"];
  if (!process.env.ADMIN_TOKEN) return false;
  return String(token || "").trim() === String(process.env.ADMIN_TOKEN).trim();
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (!isAuthorized(req)) return res.status(401).json({ error: "Unauthorized" });

  const base = (process.env.SITE_BASE_URL || "https://www.northcolumbuscleaning.com").replace(/\/$/, "");

  let url;
  try {
    url = `${base}/dashboard?t=${signBuyerToken()}`;
  } catch (e) {
    return res.status(503).json({ error: e.message });
  }

  const buyer = getBuyer();
  const out = { ok: true, url, nonce: currentNonce(), buyer: { name: buyer.name, email: buyer.email } };

  if (String(req.query?.send || "") === "1") {
    // The former buyer is no longer sent dashboard links or any other email.
    out.emailed = { skipped: true, reason: "buyer delivery disabled" };
  }

  return res.status(200).json(out);
}
