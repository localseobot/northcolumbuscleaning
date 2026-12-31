// Tests for contractor onboarding: agreement versioning, insurance upload
// validation, and the completion requirements. No live GHL account needed.
// Run: node scripts/test-onboarding.mjs

import assert from "node:assert/strict";
import {
  AGREEMENT_TEXT,
  AGREEMENT_VERSION,
  ONBOARDING_DOC_SECTIONS,
  REVIEW_CHECKLIST,
} from "../api/_lib/onboarding-content.js";
import {
  CONTACT_ONBOARDING_W9_DONE,
  CONTACT_ONBOARDING_AGREEMENT_DONE,
  CONTACT_ONBOARDING_CHECKLIST_DONE,
  missingOnboardingTasks,
  contactHasCoiOnFile,
  readContactFieldByKey,
} from "../api/_lib/onboarding-fields.js";
import {
  validateCoiUpload,
  parsePolicyExpiration,
  ALLOWED_UPLOAD_TYPES,
} from "../api/_lib/coi-upload.js";

let passed = 0;
function test(name, fn) {
  try {
    fn();
    passed++;
    console.log(`  ok   ${name}`);
  } catch (e) {
    console.error(`  FAIL ${name}\n       ${e.message}`);
    process.exitCode = 1;
  }
}

console.log("\nagreement");
{
  test("version is bumped past 2026-06-v2 so old signatures stay on the prior text", () => {
    assert.equal(AGREEMENT_VERSION, "2026-12-v1");
    assert.notEqual(AGREEMENT_VERSION, "2026-06-v2");
  });
  test("requires contractor-paid general liability insurance and a current COI", () => {
    assert.match(AGREEMENT_TEXT, /general liability insurance/i);
    assert.match(AGREEMENT_TEXT, /at Contractor's own expense/);
    assert.match(AGREEMENT_TEXT, /certificate of insurance/);
    assert.match(AGREEMENT_TEXT, /Before accepting assignments/);
    assert.match(AGREEMENT_TEXT, /renewal certificate|updated certificate/i);
  });
  test("keeps Ohio law, per-job Wednesday pay, and the original liability sentence", () => {
    assert.match(AGREEMENT_TEXT, /laws of the State of Ohio/);
    assert.match(AGREEMENT_TEXT, /Wednesday of the week after/);
    assert.match(AGREEMENT_TEXT, /Monday through Sunday/);
    assert.match(AGREEMENT_TEXT, /not by the hour/);
    assert.match(
      AGREEMENT_TEXT,
      /Contractor is responsible for damage or loss caused by Contractor's negligence or willful misconduct/,
    );
  });
  test("adds the 24-hour $50 client cancellation fee passed to the contractor", () => {
    assert.match(AGREEMENT_TEXT, /twenty-four \(24\) hours/);
    assert.match(AGREEMENT_TEXT, /\$50 cancellation fee/);
    assert.match(AGREEMENT_TEXT, /extreme circumstance outside the client's control/);
    assert.match(AGREEMENT_TEXT, /pass that \$50 fee to Contractor once Company receives it/);
  });
  test("does not add a percentage cut, exit fee, or arbitration", () => {
    assert.doesNotMatch(AGREEMENT_TEXT, /percent/i);
    assert.doesNotMatch(AGREEMENT_TEXT, /exit fee/i);
    assert.doesNotMatch(AGREEMENT_TEXT, /arbitrat/i);
  });
  test("onboarding review copy mentions insurance", () => {
    assert.ok(ONBOARDING_DOC_SECTIONS.some((s) => /insurance/i.test(s.heading + s.body)));
    assert.ok(REVIEW_CHECKLIST.some((item) => /certificate of insurance/i.test(item)));
  });
}

console.log("\nCOI upload validation");
{
  const pdf = Buffer.from("%PDF-1.4 test").toString("base64");
  const today = new Date("2026-12-31T12:00:00Z");

  test("accepts a PDF with insurer and a current expiration", () => {
    const r = validateCoiUpload(
      {
        insurerName: "  Acme Mutual  ",
        expirationDate: "2027-06-01",
        fileBase64: pdf,
        fileType: "application/pdf",
      },
      today,
    );
    assert.equal(r.ok, true);
    assert.equal(r.insurerName, "Acme Mutual");
    assert.equal(r.expiration, "2027-06-01");
  });
  test("accepts PNG and JPEG photos", () => {
    for (const fileType of ["image/png", "image/jpeg", "image/webp"]) {
      assert.equal(ALLOWED_UPLOAD_TYPES.has(fileType), true);
      const r = validateCoiUpload(
        {
          insurerName: "Acme",
          expirationDate: "2027-01-01",
          fileBase64: pdf,
          fileType,
        },
        today,
      );
      assert.equal(r.ok, true);
    }
  });
  test("rejects a missing insurer, missing file, or disallowed type", () => {
    assert.equal(
      validateCoiUpload(
        { expirationDate: "2027-01-01", fileBase64: pdf, fileType: "application/pdf" },
        today,
      ).ok,
      false,
    );
    assert.equal(
      validateCoiUpload(
        { insurerName: "Acme", expirationDate: "2027-01-01", fileType: "application/pdf" },
        today,
      ).status,
      400,
    );
    assert.equal(
      validateCoiUpload(
        {
          insurerName: "Acme",
          expirationDate: "2027-01-01",
          fileBase64: pdf,
          fileType: "application/msword",
        },
        today,
      ).status,
      400,
    );
  });
  test("rejects an expired policy", () => {
    const r = parsePolicyExpiration("2026-12-30", today);
    assert.equal(r.ok, false);
    assert.match(r.error, /expired/);
  });
  test("accepts a policy that expires today", () => {
    const r = parsePolicyExpiration("2026-12-31", today);
    assert.equal(r.ok, true);
  });
}

console.log("\nonboarding completion");
{
  const contact = (fields) => ({ customFields: fields });

  test("W-9, agreement, and checklist are not enough without a COI", () => {
    const c = contact([
      { id: CONTACT_ONBOARDING_W9_DONE, value: "yes" },
      { id: CONTACT_ONBOARDING_AGREEMENT_DONE, value: "yes" },
      { id: CONTACT_ONBOARDING_CHECKLIST_DONE, value: "yes" },
    ]);
    assert.deepEqual(missingOnboardingTasks(c), ["coi"]);
  });
  test("all four tasks clear the missing list", () => {
    const c = contact([
      { id: CONTACT_ONBOARDING_W9_DONE, value: "yes" },
      { id: CONTACT_ONBOARDING_AGREEMENT_DONE, value: "yes" },
      { id: CONTACT_ONBOARDING_CHECKLIST_DONE, value: "yes" },
      { key: "contact.onboarding_coi_done", value: "yes" },
    ]);
    assert.equal(contactHasCoiOnFile(c), true);
    assert.deepEqual(missingOnboardingTasks(c), []);
  });
  test("reads a COI done flag by resolved field id", () => {
    const c = contact([{ id: "coiDoneId", value: "yes" }]);
    assert.equal(contactHasCoiOnFile(c, { done: "coiDoneId" }), true);
    assert.equal(readContactFieldByKey(c, "onboarding_coi_done"), null);
  });
}

console.log(`\n${passed} passed${process.exitCode ? " — WITH FAILURES" : ""}\n`);
