**English** · [Français](README.fr.md)

# Supplier risk agent

**A 0.8-billion-parameter model, run on a laptop, reads the news and flags the articles that announce a risk for one of a client's suppliers.**

![Animated diagram: one article goes from the GDELT news feed through the collector, the harness, the Kev-0.8B model and the rules in code to the alert on screen, then the bench's real measurements](docs/demo.gif)

*One article's path, then the bench's measurements.*

## Results

| What | Score |
|---|---|
| Sealed exam 1 (240 articles, pass mark 224) | **205 / 240 (85.4 %)**, not passed |
| Model alone, 1,020 tuning articles | 76.18 % |
| Best harness, same 1,020 tuning articles | 90.39 % (922 / 1,020) |
| Best harness, the 702 tuning articles the search had never seen | about 88 % |
| Windows app vs bench, 100 articles | same decisions on 100 / 100 |

The exam score is the one to read first: the 90.39 % is measured on articles used to improve the harness. The gap between the two is overfitting to those articles; a hidden control set was added for that reason.

## How it works

- **Watch a supplier list.** 94 suppliers from a client case; articles come from the GDELT news feed and are read in full on the publisher's site.
- **Three verdicts.** Risk, to check, no risk. A signal is a listed supplier hit by an event still under way, among six types: production, labor, legal, financial, price or shortage, cyber.
- **Sources checked by code.** A signal becomes a risk only if the site is in a closed list of 2,033 reliable domains; otherwise a person decides.
- **Model left as is.** [Kev-0.8B](https://github.com/jaredpalmer/kev) is an open-source decision model by Jared Palmer (Apache-2.0), built on Qwen3.5-0.8B-Base; it is used without changing its weights. Only the harness around it (questions, splitting, rules) is improved, by [La boucle](https://github.com/anthohunt/la-boucle-engine) ("the loop", my harness-improvement method): a researcher agent proposes trials, each is measured, a sealed exam decides.
- **Windows app.** A standalone `.exe` in English: articles with their verdict, an alert on a risk, the agent's reasoning.

## Architecture

![Supplier risk agent architecture: GDELT lists articles, the collector fetches the full text from the publisher, the harness asks Kev-0.8B questions on the laptop, the rules in code turn its answers into risk, to check or no risk, and the window alerts the buyer](docs/architecture.svg)

## Article sets

| Set | Size | Use | Seen while improving the harness |
|---|---|---|---|
| Tuning | 1,020 | trials of La boucle are measured on it | yes |
| Verification | 240 | balanced across the three verdicts, pass mark 224 | no |
| Sealed exam | 240 | balanced across the three verdicts, pass mark 224, decides | no |
| Hidden control | not published | added after exam 1 to catch overfitting | no |

## App

Runs the harness that sat exam 1. 2.57 GB in all (model 1.52 GB, llama.cpp engine 0.94 GB, app 0.11 GB). 3.97 s per article on average, measured on a GPU shared with the bench, not on the target laptop.

## Limits

- Exam 1 was not passed (205 / 240 for a pass mark of 224); exam 2 has not been taken.
- Only overall accuracy is published here; no per-verdict figures, so the rate of missed risks is not shown.
- The speed figure comes from a shared GPU; the engine is llama.cpp with CUDA, which assumes an NVIDIA GPU.
- The code, the data and the app are a confidential client deliverable: nothing here can be rerun.

## Status

Paused since October 2026. Exam 2 not taken. This repository holds only this description and its diagrams.

**Stack.** Kev-0.8B, Python, PyTorch and transformers on the bench, llama.cpp (CUDA) in the app, PyInstaller for the Windows executable, GDELT for the article feed.

## License

The text and diagrams of this repository are under [CC BY 4.0](LICENSE). The project's code and data are not published.

---

**Anthony Hunt** · [Project page on ingevision.cloud](https://ingevision.cloud/en/?p=risque-fournisseur) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
