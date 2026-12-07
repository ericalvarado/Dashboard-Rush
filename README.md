# Dashboard Rush

A browser game for data visualization students. Players act as junior data analysts who must build a one-screen dashboard for a customer in a hurry. For each business question they choose the measure, group-by field, aggregator, sort and Top N, visual type, size and title. Then they lay the visuals out on a 6 × 8 grid. **Evaluate** scores the choices and the layout against an 80% target.

Created by Eric Alvarado for his data visualization courses.

## Levels

Players pick a level from the drop-down. Each level has its own accent color, board and leaderboard, and its questions appear in random order (reshuffled on **Start over**).

| Level | Dataset | Questions | Color |
|---|---|---|---|
| 1 · IT Help Desk | 100,000 tickets | 6 | Red |
| 2 · Soda Sales | 3,725 retailer orders, 2022 | 7 | Blue |
| 3 · Superstore | 9,994 order lines, 2014–2017 | 8 | Green |

## Run it locally

Open `index.html` in a browser. No server or build step is needed.

## Deploy to GitHub Pages

1. Create a new repository on GitHub, for example `dashboard-rush`.
2. Upload everything inside this `site` folder to the repository root, keeping the `tools` folder. The `datasets` folder does not need to be published. You can drag them into **Add file → Upload files**, or push with git:
   ```
   git init
   git add .
   git commit -m "Dashboard Rush"
   git branch -M main
   git remote add origin https://github.com/<your-user>/dashboard-rush.git
   git push -u origin main
   ```
3. In the repository, open **Settings → Pages**. Set **Source** to *Deploy from a branch*, choose `main` and `/ (root)`, then click **Save**.
4. After a minute or two the game is live at `https://<your-user>.github.io/dashboard-rush/`.

## Leaderboard

GitHub Pages hosts static files only, so this version keeps each level's leaderboard **on the player's device** (browser storage). A shared, all-player leaderboard needs a small backend such as Firebase or Supabase; the hooks are `subLB()` and `post()` in the script. The Claude-hosted version uses a shared leaderboard automatically.

## Change questions, answer keys or scoring

Edit the `LV` object near the top of the script in `tools/template.html`, then rebuild. Each level lists its brief, data dictionary, measures, group-by fields and `key` (its questions). Each question sets:

- `vis`: points per visual type (max 10)
- `meas`: points per measure field (max 5)
- `grp`: points per group-by field (max 5)
- `agg`: points per `measure|aggregator` pair (max 10)
- optional `opts` and `optMax`: bonus for sort and Top N

Layout scoring (50 points) is in `scorePlace()`.

## Rebuild after changing data or the template

The game embeds pre-computed aggregates, not the raw data, so it loads fast.

```
pip install pandas numpy
python3 tools/build.py            # reads ../datasets by default
```

Date handling: both sales datasets use day-first dates. `soda-sales.csv` has `Date` as DD-MM-YYYY. In `superstore.csv`, `Order Date` is DD/MM/YYYY. The build reads both day-first and derives Month, Quarter and Year from them.

## Files

| Path | Purpose |
|---|---|
| `index.html` | The game. This is the only file GitHub Pages needs. |
| `.nojekyll` | Tells GitHub Pages to serve files as-is. |
| `tools/template.html` | Game source, with a `__DATA__` placeholder. |
| `tools/build.py` | Builds `index.html` from `../datasets` and the template. |


| `../datasets/` | Source data, kept beside the site folder (see the top-level README). |
