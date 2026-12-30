# AICO Open Governance Toolkit

**Strumenti pratici, gratuiti e bilingui per board e team executive che vogliono governare l'AI con metodo.**

[English](README.md) · [Italiano](README.it.md)

> **Stato:** v1.0.0 — 28 dicembre 2026.  
> **Strumento interattivo:** [Quick Scan di prontezza AI per il board](https://sp-aico.github.io/aico-governance-toolkit/)  
> **Mirror:** [Hugging Face static Space](https://huggingface.co/spaces/AICOSP/aico-governance-toolkit)

**Guida per board:** [Board AI Readiness: toolkit aperto e gratuito](https://www.swisspresence.com/board-ai-readiness-toolkit/)

## Che cos'è

Un piccolo toolkit "clean-room" per aiutare un board o un team executive ad avviare una discussione strutturata sulla governance AI:

- un quick scan di prontezza in 10 domande (inglese e italiano);
- una scheda di supervisione degli agenti AI;
- un inventario dei casi d'uso AI in CSV e JSON;
- un registro delle decisioni AI in CSV e JSON;
- una checklist di una pagina per il board;
- esempi sintetici, test e uno strumento statico che gira solo nel browser.

Il quick scan gira interamente nel browser: nessun login, nessun cookie, nessuna analytics, nessun dato inviato. Il resto del toolkit è Markdown, CSV e JSON.

## Apri il quick scan

[![Quick Scan di prontezza AI per il board](docs/assets/quick-scan.png)](https://sp-aico.github.io/aico-governance-toolkit/)

Lo strumento pone dieci domande su cinque dimensioni: strategia e valore; governance e responsabilità; rischio, dati e sicurezza; persone e operazioni; supervisione e reporting. Ogni risposta vale 0, 1 o 2; il totale è su 20. È un supporto alla discussione, non una certificazione.

Esempio di risultato con risposte sintetiche (non una valutazione reale):

![Esempio di risultato con risposte sintetiche](docs/assets/quick-scan-results.png)

## Cosa trovi

| Percorso | Contenuto |
|---|---|
| `docs/index.html`, `docs/app.js`, `docs/questions.*` | Quick scan statico (EN/IT) |
| `docs/quick-scan.md`, `docs/quick-scan.it.md` | Quick scan stampabile (EN/IT) |
| `templates/ai-agent-oversight-card.md` + `.it.md` | Scheda di supervisione, bilingue |
| `templates/ai-use-case-inventory.csv` / `.json` | Template inventario casi d'uso |
| `templates/ai-decision-log.csv` / `.json` | Template registro decisioni |
| `templates/board-one-page-checklist.md` + `.it.md` | Checklist di una pagina per il board |
| `examples/` | Solo esempi sintetici |
| `tests/` | Controlli riproducibili |
| `SOURCES.md` | Riferimenti e metodo |

## A chi serve

Board, team executive, PMI, family office e responsabili di rischio o tecnologia che vogliono un vocabolario comune e un punto di partenza. È utile anche a chi facilita un workshop. Il toolkit è gratuito e non richiede registrazione.

## Cosa non è

Questa è un'autovalutazione educativa. **Non** è un audit, una certificazione, consulenza legale o una garanzia di conformità. I punteggi sono un'euristica per strutturare la discussione. Il toolkit non è affiliato, approvato o certificato da NIST, OWASP, Unione europea o altri enti. I riferimenti servono per approfondire; verifica sempre il testo ufficiale vigente per decisioni legali o regolatorie.

## Esegui il quick scan in locale

La pagina non richiede build. Apri `docs/index.html` in un browser oppure servi la cartella:

```bash
python3 -m http.server 8000 --directory docs
# poi apri http://localhost:8000/
```

## Come usarlo

1. Apri il quick scan e rispondi alle dieci domande come piccolo board o gruppo executive.
2. Annota le dimensioni con il punteggio più basso e le azioni suggerite.
3. Usa la scheda di supervisione e i registri di inventario e decisioni con i responsabili.
4. Ripeti lo scan con cadenza definita; confronta l'evidenza, non solo il punteggio.

## Contribuisci

I contributi sono benvenuti: formulazione delle domande, traduzioni, template, esempi, test e accessibilità. Leggi [CONTRIBUTING.md](CONTRIBUTING.md). Non inserire dati riservati, di clienti o personali; usa esempi sintetici. Nessuna pull request solo di marketing, nessuna comunicazione massiva automatica e nessuna dichiarazione di certificazione o conformità legale.

## Fonti e metodo

Il quick scan è contenuto originale, ispirato a risorse pubbliche di governance e sicurezza. Vedi [SOURCES.md](SOURCES.md) e [la pagina web delle fonti](docs/sources.html). Il toolkit non riproduce né certifica quei framework.

## Licenza

- **Codice** (HTML, CSS, JavaScript, test, script): MIT — vedi [LICENSE](LICENSE).
- **Contenuti** (domande, template, guide, esempi): Creative Commons Attribution 4.0 International — vedi [LICENSE-CONTENT](LICENSE-CONTENT).

Attribuzione: **AICO / Swisspresence**, con link a questo repository.

## Realizzato da

AICO / Swisspresence — [swisspresence.com](https://www.swisspresence.com/).  
Serve una revisione facilitata per il board? Vedi [swisspresence.com/advisor](https://www.swisspresence.com/advisor/).

---

**Nessuna analytics. Nessun login. Nessun dato inviato.**
