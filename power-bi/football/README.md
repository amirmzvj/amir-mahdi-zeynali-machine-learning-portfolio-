# Football Intelligence — Power BI Sports Analytics

A second Power BI portfolio project, deliberately unlike the retail one: a fictional football league analysed like a professional club data department — Elo ratings, xG, player percentiles, style clusters, a match-prediction backtest and a 10,000-run Monte Carlo title simulation.

**[▶ Live interactive preview](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/football.html)** · Retail project: [../README.md](../README.md) · [live retail preview](https://amirmzvj.github.io/amir-mahdi-zeynali-machine-learning-portfolio-/power-bi.html)

> **Honesty note:** every team, player and match is **synthetic** (deterministic, seed 42; invented names, no real clubs or trademarks). Team attack/defence ratings drive Poisson scorelines with a home-advantage term; xG, shots and possession are generated consistently with those ratings. A `.pbix` is binary and not stored in Git; this folder ships data + Power Query + DAX + report spec to rebuild it in Power BI Desktop (~30 min).

## Headline findings (computed from the data)

| Finding | Value |
|---|---:|
| Matches / player-seasons | 720 / 1,200 (16 teams, 2023–2025) |
| 2025 champion | Milltown Wanderers (68 pts) |
| Home advantage | 52.2% home wins vs 27.2% away; 1.74 vs 1.16 goals/match |
| Biggest xG over-performance (2025) | Northbridge United (+16.6 goals above xG) |
| Elo–Poisson prediction backtest (2025) | 59.2% accuracy, log-loss 0.940 (base-rate baseline 54.2% / 1.005) |
| Monte Carlo title favourite (after round 15, 2025) | Milltown Wanderers — 75.5% of 10,000 simulations |
| Most undervalued player | Arman Zanetti (Ravenhill) — performance index 66, market value €2.0m |
| Top scorer 2025 | Denis Amini (18 goals) |

[`analysis.ipynb`](analysis.ipynb) reproduces these numbers from the CSVs.

## Semantic model

```mermaid
erDiagram
    dim_team ||--o{ fact_match : "home_team_id / away_team_id"
    dim_date ||--o{ fact_match : match_date
    dim_player ||--o{ fact_player_season : player_id
    dim_team ||--o{ fact_player_season : team_id
    dim_team ||--o{ dim_player : team_id
```

Relationships: `fact_match[home_team_id]` and `[away_team_id]` → `dim_team[team_id]` (one active, one via USERELATIONSHIP, or use the derived `league_tables` for standings); `fact_player_season[player_id]` → `dim_player`, `[team_id]` → `dim_team`; `fact_match[match_date]` → `dim_date[date]`. Single-direction filters from dimensions to facts.

## Data dictionary

| Table | Rows | Grain / key columns |
|---|---:|---|
| `data/fact_match.csv` | 720 | One match: season, round, date, home/away team, goals, xG, shots, shots on target, possession, corners, fouls, cards, attendance |
| `data/fact_player_season.csv` | 1,200 | One player-season: minutes, goals, assists, xG, xA, key passes, tackles, interceptions, progressive passes/carries, age, market value (€m) |
| `data/dim_team.csv` | 16 | Invented team, city, stadium, founded, colour |
| `data/dim_player.csv` | 400 | Invented player, team, position (GK/DEF/MID/FWD), birth year |
| `data/dim_date.csv` | ~1,035 | Calendar with football season |
| `data/derived/` | 10 tables | League tables, Elo history/latest, team xG, player ratings & percentiles, undervalued players, age curve, style clusters, title simulation, prediction backtest |

## Analytics layer

- **Elo ratings** updated match-by-match (K=24, goal-difference multiplier, +65 home edge); mean Elo stays 1500 by construction.
- **xG analysis** — goals minus xG separates finishing variance from chance creation, for teams and players.
- **Player percentiles** within position-season (G+A/90, xG+xA/90, key passes, tackles, interceptions, progressive passes/carries) → performance index, value gap vs market value, age curve.
- **Style clusters** — k-means (k=4) on possession, shots, fouls and directness → Possession control / High press / Direct attack / Low block profiles.
- **Prediction backtest** — pre-match Elo → Poisson goal rates → win/draw/loss probabilities for all 240 matches of 2025, scored against a base-rate baseline.
- **Monte Carlo title race** — from the round-15 table of 2025, remaining fixtures simulated 10,000 times (seeded) → title / top-4 / relegation probabilities.

## Report design (3 pages, stadium-night theme)

Theme: deep green `#07130C`, pitch green `#0E2A1A`, volt lime `#C6F135`, white text; bold condensed headlines.

1. **League** — standings table (position, form dots, points, GD, xG diff), Elo leaderboard bar, Monte Carlo title-probability bars, home-advantage KPI cards. Slicers: season, round.
2. **Teams** — xG created vs goals scatter (diagonal = par), style-cluster scatter (possession vs directness, coloured by cluster), form/Elo trend line, drill-through to a team page.
3. **Players** — percentile radar (two-player comparison via field parameters), G+A/90 vs market-value scatter (undervalued = top-left), age-curve line, what-if transfer-budget slider driving Simulated Elo / win %.

## Rebuild in Power BI Desktop (~30 min)

1. Get Data → Text/CSV for the five `data/*.csv` tables and the `data/derived/*.csv` tables you want as report tables.
2. Paste each `power-query/*.pq` into Advanced Editor for its table (adjust the file path).
3. Create the relationships above; mark `dim_date` as the date table.
4. Paste `dax/measures.dax` measures into a measures table; add the Transfer Budget what-if parameter (0–100, step 5).
5. Apply the stadium-night theme colours, build the three pages from the spec, add season/position slicers and team drill-through.
