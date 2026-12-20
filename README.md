# Shikata Academy — website

The public website of Shikata Academy, a classroom role-playing game for teachers:
**https://shikata-academy.com**

Plain HTML, CSS and JavaScript. No build step, no dependencies, no cookies, no adverts.

Visits are counted with [GoatCounter](https://www.goatcounter.com): how many, which page, which
site sent the visitor, country, and kind of device. It stores nothing in the visitor's browser
and keeps no IP address, so nobody is identified. It is the only thing on the page that comes
from another site, and it is pinned to one exact version.
GitHub Pages serves this repository as it is.

| File | What |
|---|---|
| `index.html`, `styles.css`, `app.js` | The page |
| `data/phases.json` | The stages of the roadmap in plain words. Edited by hand |
| `data/progress.json` | Steps done per stage and short notes. **Generated**, do not edit |
| `tools/update_progress.py` | Reads the progress from the project's work list |
| `.github/workflows/update-roadmap.yml` | Runs that script every hour |
| `robots.txt`, `sitemap.xml`, `404.html` | What search engines read, and the page shown for a wrong address |
| `CONTRIBUTING.md` | How a change gets in: issue, pull request, approval |
| `.github/workflows/pr-checks.yml` | Checks the title and the issue of every pull request |
| `assets/` | The crest (original drawing; free to use for Shikata Academy) and the picture shown when the page is shared |

## See it on your computer

```
python3 -m http.server 8000
```
and open http://localhost:8000.

## How the roadmap stays up to date

The game itself is developed in a private repository. Once an hour this repository asks it for two
things only: how many steps each stage has and how many are done, and the one-sentence public
notes that the team writes by hand for finished steps worth telling. Nothing else is copied.
