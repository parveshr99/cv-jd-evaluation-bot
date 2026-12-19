# CV–JD Evaluation Bot

A first-pass CV screening assistant built with structured ChatGPT/Claude prompts. It evaluates a CV strictly against a job description and produces a consistent, evidence-backed shortlist recommendation — **a human makes every final decision**.

## The problem

First-pass CV screening is slow, and two reviewers rarely judge the same CV the same way. Hours disappear before anyone talks to a candidate, and inconsistent screening quietly filters out good profiles.

## How it works

1. Paste the [master prompt](prompt-and-rubric.md) into ChatGPT or Claude.
2. Replace `[JOB DESCRIPTION]` and `[CV TEXT]` with the actual texts (strip candidate names/contact details first if your policy requires it).
3. The model returns a structured evaluation:
   - Must-have and nice-to-have requirements: Met / Partially met / Not evidenced, each with a quoted evidence line
   - Experience fit and domain/tools fit, with evidence
   - Gaps, risks, and claims to verify in interview
   - Five targeted interview probes
   - Area scores (0–5) and an overall match percentage, ending with a Shortlist / Hold / Reject recommendation *for human review*
4. Verify every evidence quote against the CV, then record your own decision.

## Scoring rubric

| Area | Weight | What earns a high score |
| --- | --- | --- |
| Must-haves | 40% | All met with direct evidence |
| Experience fit | 25% | Years **and** scope (ownership, team size) match |
| Domain & tools | 20% | Direct domain match; adjacent domain with transferable tools scores mid |
| Evidence quality | 15% | Quantified achievements over generic duty lists |

## Guardrails

- **Human decides.** The bot shortlists and explains; it never rejects finally on its own.
- **JD-stated criteria only.** Nothing about a candidate's personal characteristics is considered or inferred.
- **Missing = "Not evidenced."** The prompt forbids assuming information that isn't in the CV.
- **Verify quotes.** Models can misquote — check evidence lines before acting.
- **Consistency.** Same prompt and rubric for every CV against a given JD; log scores so decisions are auditable.
- **Privacy.** Never paste candidate data into tools your organization hasn't approved.

## Files

- [prompt-and-rubric.md](prompt-and-rubric.md) — the master prompt and full rubric
- [examples/sample-evaluation.md](examples/sample-evaluation.md) — a worked example with a fictional CV/JD pair

## Why I built it

I work in PMO and project delivery, where profile screening for project staffing is a recurring bottleneck. The win isn't just speed — it's consistency: two reviewers, same rubric, same result. This repo shares the generic version of the prompt logic, with no client or candidate data.

*Part of my [PMO Automation Diary](https://github.com/parveshr99/pmo-automation-diary) — practical AI automation for project-management work.*
