# Built with Claude Code

Author: **Sankalp Dharana**

Twenty-six projects built with [Claude Code](https://code.claude.com) in 2026: a memory plugin for Claude Code itself, Bayesian and Monte Carlo
models of how Indian courts and regulators behave, legal research, drafting and study skills,
document tooling, and a set of macOS-native tools that do the jobs of ffmpeg, Whisper and Tesseract.

## The projects

### Claude Code extensions → [`claude-code/`](claude-code)

| # | Project | What it is |
|---|---|---|
| 1 | [recall](claude-code/recall) | Persistent memory plugin for Claude Code: six lifecycle hooks, one SQLite file with full-text search, no worker, no API key |
| 2 | [linkedin-warm-intros](claude-code/linkedin-warm-intros) | Skill that maps paths into any target firm from a LinkedIn export and drafts the outreach |
| 3 | [reasoning-profile](claude-code/reasoning-profile) | Skill that encodes a reasoning profile (context first, systems and loops, AI gets the task, not the authority) |
| 4 | [x-lists-weekly-sync](claude-code/x-lists-weekly-sync) | Scheduled browser agent that sorts new X follows into private Lists every Sunday |
| 5 | [second-brain](claude-code/second-brain) | Schema for an LLM-maintained personal wiki (Karpathy's LLM-wiki pattern), with Claude as the only writer |

### Legal analytics → [`legal-analytics/`](legal-analytics)

| # | Project | What it is |
|---|---|---|
| 6 | [section-34-predictor](legal-analytics/section-34-predictor) | Offline web app and Python engine: chance an arbitral award is set aside under s 34, updated by the judge's record and the case evidence |
| 7 | [section-34-undecided-cases](legal-analytics/section-34-undecided-cases) | Bayesian competing-risks model of the s 34 petitions that published statistics leave out |
| 8 | [judge-history-test](legal-analytics/judge-history-test) | Simulation on invented judges: when does a judge's track record help a forecast, and when does it mislead? |
| 9 | [cci-combinations-dataset](legal-analytics/cci-combinations-dataset) | All 1,501 merger filings listed by the Competition Commission of India, 2011–2026, in one CSV |
| 10 | [deal-close-forecast](legal-analytics/deal-close-forecast) | Monte Carlo forecast of when an Indian PE deal closes, using real CCI waiting times |

### Legal writing → [`documents/`](documents)

| # | Project | What it is |
|---|---|---|
| 11 | [docx-oscola-footnotes](documents/docx-oscola-footnotes) | Turns `⟦KEY⟧` markers into real Word footnotes in OSCOLA 5th edition style (no *ibid*, short forms with "(n X)") |

### macOS-native tools → [`macos-tools/`](macos-tools)

| # | Project | What it is |
|---|---|---|
| 12 | [ocr-vision](macos-tools/ocr-vision) | OCR for image-only judgment PDFs with Apple Vision |
| 13 | [transcribe-speech](macos-tools/transcribe-speech) | On-device speech-to-text with timestamps |
| 14 | [video-frames](macos-tools/video-frames) | Keeps only the video frames where the picture changes (one per slide) |
| 15 | [pdf-render-pages](macos-tools/pdf-render-pages) | PDF pages to PNG at any DPI |
| 16 | [contact-sheet](macos-tools/contact-sheet) | Many images into one labelled grid |
| 17 | [slides-to-video](macos-tools/slides-to-video) | Slide deck + script → narrated MP4, using the Mac's own voice and AVFoundation |

### Decision models → [`decision-models/`](decision-models)

| # | Project | What it is |
|---|---|---|
| 18 | [elective-grade-simulator](decision-models/elective-grade-simulator) | Monte Carlo of the final grade in each elective, from each course's assessment weights |
| 19 | [competition-odds](decision-models/competition-odds) | Chain-of-gates model of the odds of being selected for a competition abroad, with correlated risks and a leverage ranking |

### Legal skills → [`legal-skills/`](legal-skills)

| # | Project | What it is |
|---|---|---|
| 20 | [analytical-law-essay](legal-skills/analytical-law-essay) | Drafts analytical essays and research papers: dialectical plan, word budget, OSCOLA 5th edition |
| 21 | [academic-notes](legal-skills/academic-notes) | Lecture material into exam-ready notes with active-recall questions, saved to Notion |
| 22 | [law-tech-soc](legal-skills/law-tech-soc) | Critical frame for algorithmic governance and AI regulation questions |
| 23 | [law-student-voice](legal-skills/law-student-voice) | Rewrites so the piece reads like a thoughtful law student, not an AI |
| 24 | [academic-voice-writer](legal-skills/academic-voice-writer) | Matches your own academic style from a writing sample |
| 25 | [research-memo](legal-skills/research-memo) | Indian-law research memo: authority-ranked research, every citation checked, Word file with footnotes |
| 26 | [legal-drafting](legal-skills/legal-drafting) | Deal documents, DD reports, notes to partners and litigation drafting, with Indian-law checklists |

The folder's README also credits skills by others that I use alongside these.

## Notes

Where a model uses an estimate instead of data, the code says so. No personal data
(contacts, messages, wiki pages) is included.

## Running things

Most projects are a single Python or Swift file. Python projects need Python 3.9+ and the
packages listed in their README (usually `numpy`, sometimes `scipy`, `python-docx` or
`numpyro`). Swift tools need macOS and the Xcode command-line tools. Each folder's README has
the exact commands.

## Licence

Code is released under the [MIT licence](LICENSE), © 2026 Sankalp Dharana. The CCI dataset is
compiled from public records on cci.gov.in.
