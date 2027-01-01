// Validation for contractor certificate-of-insurance uploads.
// Mirrors the W-9 upload limits: PDF or photo, ~3 MB binary.

export const MAX_UPLOAD_B64 = 4_000_000; // ~3 MB binary
export const ALLOWED_UPLOAD_TYPES = new Set([
  "application/pdf",
  "image/png",
  "image/jpeg",
  "image/webp",
]);

export function stripDataUrl(s) {
  return s ? String(s).replace(/^data:[^;]+;base64,/, "") : "";
}

export function normalizeInsurerName(value) {
  return String(value || "")
    .trim()
    .replace(/\s+/g, " ")
    .slice(0, 120);
}

// Accept YYYY-MM-DD. Policy must still be current (expiration today or later).
export function parsePolicyExpiration(value, today = new Date()) {
  const raw = String(value || "").trim();
  if (!/^\d{4}-\d{2}-\d{2}$/.test(raw)) {
    return { ok: false, error: "Please enter the policy expiration date." };
  }
  const [y, m, d] = raw.split("-").map(Number);
  const exp = new Date(Date.UTC(y, m - 1, d));
  if (
    exp.getUTCFullYear() !== y ||
    exp.getUTCMonth() !== m - 1 ||
    exp.getUTCDate() !== d
  ) {
    return { ok: false, error: "Please enter a valid policy expiration date." };
  }
  const todayUtc = Date.UTC(
    today.getUTCFullYear(),
    today.getUTCMonth(),
    today.getUTCDate(),
  );
  if (exp.getTime() < todayUtc) {
    return {
      ok: false,
      error: "That certificate looks expired. Please upload a current policy.",
    };
  }
  return { ok: true, date: raw };
}

/**
 * @returns {{ok: true, insurerName: string, expiration: string, mimeType: string, base64: string} | {ok: false, status: number, error: string}}
 */
export function validateCoiUpload(body = {}, today = new Date()) {
  const insurerName = normalizeInsurerName(body.insurerName);
  if (!insurerName) {
    return { ok: false, status: 422, error: "Please enter the insurer name." };
  }

  const exp = parsePolicyExpiration(body.expirationDate, today);
  if (!exp.ok) return { ok: false, status: 422, error: exp.error };

  const b64 = stripDataUrl(body.fileBase64);
  if (!b64) {
    return { ok: false, status: 400, error: "No file uploaded." };
  }
  if (b64.length > MAX_UPLOAD_B64) {
    return {
      ok: false,
      status: 413,
      error:
        "File is too large. Please upload under 3 MB (try a lower-resolution photo).",
    };
  }

  const mimeType = String(body.fileType || "application/pdf");
  if (!ALLOWED_UPLOAD_TYPES.has(mimeType)) {
    return {
      ok: false,
      status: 400,
      error: "Please upload a PDF or photo (PNG/JPG) of your certificate of insurance.",
    };
  }

  try {
    Buffer.from(b64, "base64");
  } catch {
    return { ok: false, status: 400, error: "Could not read the uploaded file." };
  }

  return {
    ok: true,
    insurerName,
    expiration: exp.date,
    mimeType,
    base64: b64,
  };
}
