# CV–JD Match Evaluation: Prompt & Rubric Template

A reusable, generic template for evaluating a CV against a job description with ChatGPT/Claude.
Prepared for Parvesh Raj's profile-evaluation bot work. Contains no client or candidate data.
Use it for first-pass screening support only — a human makes every final decision.

## How to use

1. Paste the master prompt below into ChatGPT or Claude.
2. Replace [JOB DESCRIPTION] and [CV TEXT] with the actual texts (remove candidate names/contact details first if your policy requires it).
3. Review the structured output, verify every "evidence" quote against the CV, and record your own decision.

## Master prompt

You are assisting with first-pass CV screening. Evaluate the CV strictly against the job description, using only job-relevant criteria stated in the job description. Do not consider or infer anything about the candidate's age, gender, nationality, religion, or any other personal characteristic. If information is missing from the CV, mark it "Not evidenced" — never assume it.

JOB DESCRIPTION:
[JOB DESCRIPTION]

CV:
[CV TEXT]

Produce exactly this output:

1. MUST-HAVE REQUIREMENTS — For each must-have in the JD: Met / Partially met / Not evidenced, with a short evidence quote from the CV (or "No evidence found").
2. NICE-TO-HAVE REQUIREMENTS — Same format.
3. EXPERIENCE FIT — Total relevant years vs JD requirement; seniority signals (scope, team size, ownership) with evidence.
4. DOMAIN & TOOLS FIT — Domain match and tool/technology match, with evidence.
5. GAPS & RISKS — Missing requirements, unclear claims, employment gaps or inconsistencies to verify in interview. Flag anything that looks overstated, without accusing the candidate.
6. INTERVIEW PROBES — 5 specific questions that would verify the weakest or most important claims.
7. SUMMARY SCORE — Score each area 0–5 (Must-haves, Experience, Domain & Tools, Evidence quality), then an overall match percentage with a one-line justification. End with: "Recommendation: Shortlist / Hold / Reject — for human review."

Rules: quote evidence for every judgment; if the CV and JD use different terms for the same skill, note the equivalence; keep the whole output under 600 words; use plain language a hiring manager can scan in two minutes.

## Scoring rubric (for consistent human review)

- Must-haves (40%): all met = strong; one partial = hold for probe; any core must-have not evidenced = reject unless the JD allows equivalents.
- Experience fit (25%): years + scope match; under-scoped experience scores lower even if years match.
- Domain & tools (20%): direct domain match scores highest; adjacent domain with transferable tools scores mid.
- Evidence quality (15%): quantified achievements and specific project detail score higher than generic duty lists.

## Guardrails

- Human decides: the bot shortlists and explains; it never rejects finally on its own.
- Verify quotes: models can misquote — check evidence lines against the CV before acting.
- Consistency: use the same prompt and rubric for every CV for a given JD; log scores so decisions are auditable.
- Privacy: strip names/contact details where policy requires; never paste candidate data into tools your organization has not approved.
- Fairness: evaluate only JD-stated, job-relevant criteria; periodically review shortlist outcomes for bias.

## Post-ready summary (for the Automation Diary)

"I built a CV evaluation bot with structured ChatGPT/Claude prompts: every CV is scored against the JD on must-haves, experience, domain fit, and evidence quality — with quoted proof for each judgment and a human making the final call. The win isn't just speed; it's consistency. Two reviewers, same rubric, same result."
