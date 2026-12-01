# ASU Internship Hub

**Public application:** https://asu-internship-hub.onrender.com/

**Version:** [2.0.2 — November 30, 2026](CHANGELOG.md)

Jobs and internships near ASU Tempe, with career filters, source evidence, an interactive map, and optional transit routes.

[User guide](docs/USER_GUIDE.md) · [Setup](docs/SETUP.md) · [Windows](docs/WINDOWS.md) · [Deployment](docs/DEPLOY.md) · [Changelog](CHANGELOG.md)

The [project folder](https://github.com/jmarindiaz95/webgis-jmarindi/tree/main/project) contains the report, technical memo, architecture diagram, and dated collection evidence. Open the HTML documents in a browser and select **Save as PDF** to export them.

## Run locally

Install Git and Docker Desktop, start Docker, then run:

```sh
git clone https://github.com/jmarindiaz95/ASU_Internship_Hub.git
cd ASU_Internship_Hub
docker compose up --build -d
docker compose ps
```

When `db` and `web` are healthy, open http://127.0.0.1:8080/. Check http://127.0.0.1:8080/api/health for `status: ok` and `database: connected`.

This creates an independent PostGIS database and starts collection. Initial results take a few minutes; no workbook or access to a teammate's database is required. Windows uses Docker Desktop with WSL 2 and Linux containers; see the [Windows guide](docs/WINDOWS.md). Native Python/PostgreSQL instructions are in [Setup](docs/SETUP.md).

## Update, test, and stop

```sh
git pull --ff-only
docker compose up --build -d
docker compose exec web python -m pytest -q
```

Rebuilding the app preserves its database volume. Stop both services with `docker compose down`; the data remains. After restarting your computer, start Docker Desktop, open this folder in a terminal, and run `docker compose up -d` to reopen the app at the same local URL.

The Docker image does not include Node.js, so two offline JavaScript checks skip there; a configured native environment with Node.js on PATH, or `NODE_BINARY` set, runs the complete suite using `python -m pytest -q`.

On a configured Mac, **Start Hub.command** starts or reopens the native app. Opening an HTML file or Live Server alone does not start the Python backend and database. For startup errors, use `docker compose logs --tail 80 web db`.

## Code and data

| Path | Purpose |
| --- | --- |
| `hub/templates/index.html` | Page structure |
| `static/css/`, `static/js/`, `static/images/` | Interface assets |
| `hub/` | API, collection, classification, and location processing |
| `db/schema.sql` | Related tables and spatial database view |
| `config/` | Sources, intervals, and company-address evidence |
| `static/data/`, `scripts/download_transit.py` | Transit GeoJSON and its preparation script |
| `tests/`, `docs/` | Verification and documentation |
| `Dockerfile`, `compose.yaml`, `render.yaml` | Local and hosted setup |
| `version-1/` | Preserved original prototype |

Eight configured sources collect across 18 career disciplines. Intervals are 1 hour for ASU, 3 hours for state and large employer boards, and 6 hours for smaller employers. Collection runs while the app is awake. Browser reload reads stored records; **Check sources now** requests collection, and **Show latest jobs** updates the displayed list.

Records require a recent web check, open status, and no known closure, missing source page, or passed deadline. Spreadsheet-only examples stay hidden. Company headquarters/offices are labeled as references; unclear locations remain listed. Distances are approximate straight lines from Memorial Union. Transit layers show route alignments, not stops, arrivals, or trip planning.

The collection extension reads public JSON, RSS, and HTML, classifies listings with text rules, and keeps source-check and description history in PostGIS. It does not use an AI service at runtime. Source coverage and text rules can miss or misclassify jobs; check the original listing before applying.

Local, Docker, and Render databases are separate and do not synchronize. GitHub stores code and schema, not collected PostgreSQL records. Keep private credentials in `.env`; `data/` and `reports/` are ignored local working folders. Native users run `python manage.py init-db` after schema or source-setting changes.

## Known issues in 2.0.2

The latest page update labels pay periods Weekly/Bi-weekly/Monthly, but the API still expects any/hourly/annual. Avoid the pay-period and minimum-pay controls until those labels are corrected. The location-scope selector is empty, and schedule-flexibility checkboxes are absent; the default Phoenix scope and schedule evidence in listing details remain available.

## Contribute and publish

Use a branch, make a focused change, run the relevant checks, and open a pull request to `main`. A pull request needs to be merged before it is part of `main`.

For the current hosted workflow, deploy the latest merged commit through Render's **Manual Deploy → Deploy latest commit**, then verify the live commit and `/api/health`. Pulling locally does not update Render. Free hosting sleeps when idle and its free database expires after 30 days; see [Deployment](docs/DEPLOY.md).

Student project; not an official ASU service. Team: Jennifer Lavoe Yawa, Yahya Mohamed, Ryan Bishop, Jesús Marín Díaz, and Naji Araiza. The original design is preserved in `version-1/`; development changes are recorded in the changelog.
