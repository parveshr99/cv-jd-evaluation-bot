# CV–JD Evidence Checker

A small, local, dependency-free tool for job applicants to audit proposed CV evidence against job-description requirements. Created and maintained by Parvesh Raj, a PMO practitioner. The original project documented a prompt-based evaluation approach; this version adds an executable, deterministic citation checker for applicants reviewing their own materials.

## Why use it?

A language model can invent a plausible-looking quote. This tool checks whether an explicitly supplied quote actually appears in your CV text, without sending data to a model, uploading your documents, guessing skills, rating applicants, or making employment decisions.

## Quick start

Requires Python 3.10 or later. No package installation, API key, or internet is needed after downloading the repository.

```sh
python evidence_check.py --cv examples/cv.txt --claims examples/claims.json
```

The fictional example produces two `quote_found`, one `quote_not_found` and one `no_quote`. Exit code **1** is expected for that example. Code **0** means all supplied quotes were found; **2** means bad input.

To use your own materials, save your own CV as UTF-8 plain text, create a JSON file with objects containing `requirement` and `quote`, and pass those file paths. Use the [prompt](prompt-and-rubric.md) to prepare the JSON manually or with an approved tool. Keep personal files outside this repository.

The checker ignores letter case and whitespace differences, matches literal text rather than regular expressions, and does not emit CV contents or proposed quotations. Each file is capped at 1 MB and each list at 100 entries. It reads only the two paths you supply; no network calls or background processes.

**Limitations:** a quote's presence does not prove that an accomplishment is true or that a requirement is met. A missing quote may reflect formatting or paraphrasing. Review all evidence yourself. This project is not an ATS, not an applicant screening/ranking system, and not intended for automated hiring decisions.

## Tests

```sh
python -m unittest discover -s tests -v
```

See [sample walkthrough](examples/sample-evaluation.md), [contributing](CONTRIBUTING.md) and [security/privacy](SECURITY.md).

## Project status

Early-stage, independently maintained. Feedback, reproducible bug reports and useful contributions are welcome. No claims of external adoption, certification or production readiness.

## License

MIT; see [LICENSE](LICENSE).
