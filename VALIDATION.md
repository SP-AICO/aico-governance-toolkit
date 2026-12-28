# Validation

**AICO Open Governance Toolkit v1.0.0 · checked 2026-12-28**

## Automated tests

Command:

```bash
python3 -m unittest discover -s tests -v
```

Result: **9 tests passed**.

Checks include:

- ten questions across five dimensions, two questions per dimension;
- scoring scale 0/1/2 and contiguous result bands from 0 to 20;
- the JavaScript data bundle matches `docs/questions.json`;
- required UI strings exist in English and Italian;
- the disclaimer says it is not legal advice or certification;
- no remote scripts, remote styles, analytics or trackers in the browser tool;
- no internal paths, credentials or secret material in the public files;
- all required templates, examples and documents exist;
- CSV/JSON templates contain the required fields;
- example files are marked as synthetic.

## Headless browser check

The static page was loaded in a headless browser (Playwright/Chromium), with English locale:

- title: `AICO Board AI Readiness Quick Scan`;
- ten question fieldsets rendered;
- selecting 2 for all ten answers produced score `20` and band `Embedded`;
- switching to Italian produced `Quick Scan di prontezza AI per il board` and band `Integrato`;
- reset hid the results and returned the progress to `0 su 10 risposte`;
- no JavaScript console or page errors.

Screenshots: `docs/assets/quick-scan.png` and `docs/assets/quick-scan-results.png`.

## Link check

Checked 2026-12-28:

- NIST AI RMF — HTTP 200;
- NIST AI RMF Playbook — HTTP 200;
- OWASP GenAI Security Project — HTTP 200;
- Regulation (EU) 2024/1689 (EUR-Lex ELI) — HTTP 202 to the command-line client (anti-bot challenge); verify in a browser;
- Swisspresence analysis — HTTP 200.

## Manual review

- The tool sends no data and has no login, cookies or analytics.
- Examples are synthetic; no client, personal or confidential data.
- The repository contains no internal material, credentials or secret material.
- The toolkit is not affiliated with or endorsed by NIST, OWASP, the European Union or any other body.

## Limitations

The quick scan is a self-assessment heuristic. It is not an audit, a certification, legal advice or a guarantee of compliance. It does not test an actual AI system.
