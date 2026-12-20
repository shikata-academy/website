# Shikata Academy — website

The public website of Shikata Academy, a classroom role-playing game for teachers:
**https://shikata-academy.com**

Plain HTML, CSS and JavaScript. No build step, no dependencies, no cookies, no trackers.
GitHub Pages serves this repository as it is.

| File | What |
|---|---|
| `index.html`, `styles.css`, `app.js` | The page |
| `data/phases.json` | The stages of the roadmap in plain words. Edited by hand |
| `data/progress.json` | Steps done per stage and short notes. **Generated**, do not edit |
| `tools/update_progress.py` | Reads the progress from the project's work list |
| `.github/workflows/update-roadmap.yml` | Runs that script every hour |
| `assets/` | The crest (original drawing; free to use for Shikata Academy) |

## See it on your computer

```
python3 -m http.server 8000
```
and open http://localhost:8000.

## How the roadmap stays up to date

The game itself is developed in a private repository. Once an hour this repository asks it for two
things only: how many steps each stage has and how many are done, and the one-sentence public
notes that the team writes by hand for finished steps worth telling. Nothing else is copied.
