# Clan War Analytics

War stats dashboard for a Clash of Clans clan. Tracks every attack from regular
wars and CWL and shows it as a web page: win/loss record, star breakdowns, a
per-war trend chart, missed attacks, defense ratings, player profiles and CWL
season exports.

## How it works

1. `war_collector.py` pulls the current war, the current CWL group, the clan's
   war log and every clan member's profile from the Clash of Clans API and
   stores them in `war_data.db` (SQLite).
2. `export_data.py` writes the database out as JSON in `docs/data/`.
3. `docs/index.html` reads those files. It's a static page, so it can be
   hosted on GitHub Pages.

Past wars come from the war log, which only has results (opponent, stars,
destruction, win/loss) and lists CWL as one entry per season. Attack-by-attack
data only exists while a war is live, so run the collector regularly (the
GitHub Action does this every 15 minutes) to capture it for every war from
here on. The war log needs to be public in the clan settings.

The roster includes every current member, whether or not they've been in a
tracked war, with lifetime war stars and CWL stars from their profiles.

## Setup

You need a free account at https://developer.clashofclans.com. The collector
logs in with the email and password and creates its own API key, so you don't
have to make one by hand.

Copy `.env.example` to `.env` and fill in:

```
COC_EMAIL=...
COC_PASSWORD=...
CLAN_TAG=#XXXXXXX
```

### Running locally

```bash
python3 -m pip install -r requirements.txt
```

```bash
python3 war_collector.py && python3 export_data.py
```

```bash
python3 -m http.server 8000 -d docs
```

Then open http://localhost:8000.

There's also a Flask version of the same dashboard that reads the database
directly: `python3 app.py`, then http://localhost:5000.

### Hosting on GitHub Pages

1. Push this folder to a new **public** GitHub repo. A private repo works too,
   but at a 15 minute schedule you'll run out of free Actions minutes. Change
   the cron in `.github/workflows/update-data.yml` to `'0 * * * *'` if you go
   private.
2. Settings > Secrets and variables > Actions: add `COC_EMAIL`, `COC_PASSWORD`
   and `CLAN_TAG`.
3. Settings > Pages: deploy from branch `main`, folder `/docs`.
4. Actions > Update War Data > Run workflow, to do the first collection.

The page will be at `https://<username>.github.io/<repo>/`.

## Files

- `war_collector.py`: API to SQLite
- `export_data.py`: SQLite to JSON for the static site
- `docs/index.html`: the dashboard
- `app.py`, `templates/dashboard.html`: Flask version of the dashboard
- `rebuild_db_from_json.py`: rebuilds `war_data.db` from `docs/data/` if the database is lost
- `.github/workflows/update-data.yml`: scheduled collection
- `render.yaml`: config for hosting the Flask version on Render instead
