# AICO Open Governance Toolkit

**Practical, free and bilingual tools for boards and executive teams that want to govern AI with method.**

[English](README.md) · [Italiano](README.it.md)

> **Status:** v1.0.0 — 28 December 2026.  
> **Interactive tool:** [AICO Board AI Readiness Quick Scan](https://sp-aico.github.io/aico-governance-toolkit/)  
> **Mirror:** [Hugging Face static Space](https://huggingface.co/spaces/AICOSP/aico-governance-toolkit)

**Guide for boards:** [Board AI Readiness: Free Open Toolkit](https://www.swisspresence.com/board-ai-readiness-toolkit/)

## What this is

A small, clean-room toolkit to help a board or executive team start a structured AI governance conversation:

- a 10-question readiness quick scan (English and Italian);
- an AI agent oversight card;
- an AI use-case inventory in CSV and JSON;
- an AI decision log in CSV and JSON;
- a one-page board checklist;
- synthetic examples, tests and a static, local-only browser tool.

The quick scan runs entirely in the browser: no login, no cookies, no analytics, no data sent. The rest of the toolkit is plain Markdown, CSV and JSON.

## Open the quick scan

[![Board AI Readiness Quick Scan](docs/assets/quick-scan.png)](https://sp-aico.github.io/aico-governance-toolkit/)

The tool asks ten questions across five dimensions: strategy and value; governance and accountability; risk, data and security; people and operations; oversight and reporting. Each answer is scored 0, 1 or 2; the total is out of 20. It is a conversation aid, not a certification.

Example result from synthetic answers (not a real assessment):

![Example result from synthetic answers](docs/assets/quick-scan-results.png)

## What is inside

| Path | What it is |
|---|---|
| `docs/index.html`, `docs/app.js`, `docs/questions.*` | Static quick scan (EN/IT) |
| `docs/quick-scan.md`, `docs/quick-scan.it.md` | Printable quick scan (EN/IT) |
| `templates/ai-agent-oversight-card.md` + `.it.md` | Agent oversight card, bilingual |
| `templates/ai-use-case-inventory.csv` / `.json` | Use-case inventory template |
| `templates/ai-decision-log.csv` / `.json` | Decision log template |
| `templates/board-one-page-checklist.md` + `.it.md` | One-page board checklist |
| `examples/` | Synthetic examples only |
| `tests/` | Reproducible checks |
| `SOURCES.md` | References and method |

## Who it is for

Boards, executive teams, SMEs, family offices and risk or technology leaders who want a shared vocabulary and a starting point. It is also useful to facilitators preparing a workshop. The toolkit is free and does not require registration.

## What it is not

This is an educational self-assessment. It is **not** an audit, a certification, legal advice or a guarantee of compliance. Scores are a heuristic to structure a conversation. The toolkit is not affiliated with, endorsed by or certified by NIST, OWASP, the European Union or any other body. References are for further reading; always check the current official text for legal or regulatory decisions.

## Run the quick scan locally

The page has no build step. Open `docs/index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000 --directory docs
# then open http://localhost:8000/
```

## How to use it

1. Open the quick scan and answer all ten questions as a small board or executive group.
2. Note the lowest-scoring dimensions and the suggested next actions.
3. Use the oversight card and the inventory/decision logs with the relevant owners.
4. Re-run the scan on a defined cadence; compare the evidence, not just the score.

## Contributing

Contributions are welcome: question wording, translations, templates, examples, tests and accessibility improvements. Please read [CONTRIBUTING.md](CONTRIBUTING.md). Do not include confidential, client or personal data; use synthetic examples. No marketing-only pull requests, no automated mass outreach and no claims of certification or legal compliance.

## Sources and method

The quick scan is original content, informed by public governance and security resources. See [SOURCES.md](SOURCES.md) and [the web sources page](docs/sources.html). The toolkit does not reproduce or certify against those frameworks.

## License

- **Code** (HTML, CSS, JavaScript, tests, scripts): MIT — see [LICENSE](LICENSE).
- **Content** (questions, templates, guides, examples): Creative Commons Attribution 4.0 International — see [LICENSE-CONTENT](LICENSE-CONTENT).

Attribution: **AICO / Swisspresence**, with a link to this repository.

## Built by

AICO / Swisspresence — [swisspresence.com](https://www.swisspresence.com/).  
Need a facilitated board review? See [swisspresence.com/advisor](https://www.swisspresence.com/advisor/).

---

**No analytics. No login. No data sent.**
