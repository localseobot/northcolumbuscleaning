// Single source of truth for onboarding copy: the contractor agreement (shown
// on the page AND baked verbatim into the signed PDF) and the onboarding
// document / checklist the contractor must review.
//
// NOTE: This agreement is a practical template, not legal advice. Have counsel
// review AGREEMENT_TEXT before relying on it. Bump AGREEMENT_VERSION whenever
// the text changes so signed PDFs record which version was accepted.

export const AGREEMENT_VERSION = "2026-12-v1";
export const AGREEMENT_TITLE = "Independent Contractor Agreement";

export const AGREEMENT_TEXT = `This Independent Contractor Agreement ("Agreement") is entered into between North Columbus Cleaning LLC ("Company") and the undersigned contractor ("Contractor") as of the date of signature below.

1. RELATIONSHIP OF THE PARTIES. Contractor is an independent contractor, not an employee, partner, or agent of Company. Contractor is responsible for their own federal, state, and local taxes, including self-employment tax. Company will not withhold taxes and will report payments on IRS Form 1099 where required. Nothing in this Agreement creates an employment, joint-venture, or partnership relationship.

2. SERVICES. Contractor will perform residential and/or commercial cleaning services as assigned and accepted through Company's scheduling system. Contractor will perform services in a professional, workmanlike manner consistent with Company's published cleaning checklists and quality standards.

3. SCHEDULING AND ACCEPTANCE. Contractor may accept or decline assignments. Once an assignment is accepted, Contractor agrees to complete it as scheduled or to provide reasonable advance notice if unable to do so.

4. SUPPLIES AND EQUIPMENT. Contractor provides their own cleaning supplies and equipment (including, without limitation, vacuum, mop, cloths, and cleaning products) for all assignments, at Contractor's own expense. Any specialized products or branded materials the Company elects to provide remain Company property.

5. COMPENSATION. Company pays Contractor by the job at the per-job amount communicated at assignment (not by the hour). Following completion and verification of the work, pay is issued on Wednesday of the week after the week in which the work was completed; work weeks run Monday through Sunday. For example, jobs completed during the week of Monday, June 8 through Sunday, June 14 are paid on Wednesday, June 17.

6. CONDUCT AND CONFIDENTIALITY. Contractor will treat clients, client property, and Company information with care and respect. Contractor will keep confidential all client information, access codes, and Company business information, during and after the term of this Agreement. Contractor will not solicit Company's clients for competing services for twelve (12) months after this Agreement ends.

7. BACKGROUND AND ELIGIBILITY. Contractor represents that they are legally authorized to work and to provide the services, and consents to reasonable background screening as permitted by law.

8. INSURANCE AND LIABILITY. Contractor must carry and maintain, at Contractor's own expense, general liability insurance covering the cleaning services Contractor performs. Before accepting assignments, Contractor must provide Company with a current certificate of insurance. Contractor must keep that insurance current for as long as Contractor accepts assignments, and must provide a renewal certificate or updated certificate of insurance when the policy renews or whenever Company requests it. Contractor is responsible for damage or loss caused by Contractor's negligence or willful misconduct. Contractor agrees to promptly report any incident, breakage, or client concern to Company.

9. CLIENT CANCELLATIONS. If a client cancels an assignment within twenty-four (24) hours of the scheduled start, the client is charged a $50 cancellation fee unless the cancellation is due to an extreme circumstance outside the client's control. Company will pass that $50 fee to Contractor once Company receives it from the client.

10. TERM AND TERMINATION. Either party may terminate this Agreement at any time, with or without cause, upon written notice. Sections relating to confidentiality, non-solicitation, and payment for completed work survive termination.

11. INDEMNIFICATION. Contractor agrees to indemnify and hold Company harmless from claims arising out of Contractor's negligence, willful misconduct, or breach of this Agreement.

12. ENTIRE AGREEMENT. This Agreement is the entire agreement between the parties regarding its subject matter and may be amended only in writing. It is governed by the laws of the State of Ohio.

By signing below, Contractor acknowledges that they have read, understood, and agree to be bound by this Agreement, and that signing electronically has the same legal effect as a handwritten signature.`;

export const ONBOARDING_DOC_TITLE = "Contractor Onboarding & Standards";

// Sections rendered on the page for the contractor to review before confirming.
export const ONBOARDING_DOC_SECTIONS = [
  {
    heading: "Welcome",
    body: "Welcome to the North Columbus Cleaning LLC team! This page gets you set up to take jobs. Please review everything below carefully — confirming means you understand how we work and what clients expect.",
  },
  {
    heading: "Quality standards",
    body: "Every job follows our published room-by-room checklist for the service tier booked (Standard, Deep, or Move-In/Out). Top-to-bottom, left-to-right, nothing skipped. A senior cleaner may spot-check work. Photos before/after are encouraged.",
  },
  {
    heading: "Supplies & equipment",
    body: "You are responsible for providing your own cleaning supplies and equipment (vacuum, mop, cloths, and professional-grade products) for every job, at your own expense. Choose products suited to each home so you can meet our standards.",
  },
  {
    heading: "Insurance",
    body: "You must carry and maintain your own general liability insurance at your own expense. Upload a current certificate of insurance before accepting assignments, keep the policy current, and send a renewal or updated certificate when the policy renews or when we ask.",
  },
  {
    heading: "Professionalism",
    body: "Arrive within the scheduled window, in clean attire. Be courteous and respectful in every home. Never touch valuables, mail, or personal documents. If something is broken or a client raises a concern, report it to the office immediately — do not leave it unaddressed.",
  },
  {
    heading: "Access & security",
    body: "Treat gate codes, lockbox codes, and keys as strictly confidential. Never share client addresses or access info with anyone. Lock up when you leave exactly as instructed.",
  },
  {
    heading: "Scheduling & communication",
    body: "Accept or decline jobs promptly. If you must cancel, give as much notice as possible so we can cover the client. Keep your phone reachable during your scheduled window. If a client cancels within 24 hours, the client is charged a $50 fee unless the cancellation is due to an extreme circumstance outside their control; that fee is passed to you once the Company receives it.",
  },
  {
    heading: "Getting paid",
    body: "You're paid by the job, on Wednesday of the week after the work was completed (work weeks run Monday–Sunday). Example: jobs completed the week of Mon June 8 – Sun June 14 are paid on Wednesday, June 17. Set up direct deposit in the Booking Koala for Providers app (Profile → Payments) by connecting your bank through Stripe. You're an independent contractor responsible for your own taxes — that's why we collect your W-9.",
  },
];

// The checklist the contractor confirms they have reviewed.
export const REVIEW_CHECKLIST = [
  "I have reviewed the room-by-room cleaning checklist for each service tier.",
  "I will provide my own cleaning supplies and equipment for every job.",
  "I will carry my own general liability insurance and keep a current certificate of insurance on file.",
  "I understand I'm paid by the job on Wednesday of the week after the work is completed.",
  "I know how to set up direct deposit — connect my bank via Stripe in the Booking Koala for Providers app.",
  "I understand the professionalism and client-conduct expectations.",
  "I understand that access codes and client information are confidential.",
  "I understand the scheduling, cancellation, and communication expectations.",
  "I understand I am an independent contractor responsible for my own taxes.",
];

export const TAX_CLASSIFICATIONS = [
  "Individual/sole proprietor",
  "Single-member LLC",
  "C Corporation",
  "S Corporation",
  "Partnership",
  "LLC (C corporation)",
  "LLC (S corporation)",
  "LLC (Partnership)",
  "Trust/estate",
  "Other",
];
