# WTA API endpoint reference and client usage

This reference lists all 28 public WTA API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/wta`, `crawlora-wta`, and `crawlora-wta` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape WTA locally; Crawlora is independent from and not endorsed by WTA or its owners.

The package tracks the public API contract revision `sha256:f9b3f408207fef7565998a582bf1566d109daacf9d3363ccf21ddf3d38b89b5c` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `wta`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `coach` | `coach` | `wta.coach` | `GET /wta/coaches/{id}` | `id` (path, required) | Get a WTA coach profile |
| `coaches` | `coaches` | `wta.coaches` | `GET /wta/coaches` | `page` (query, optional), `page_size` (query, optional), `sort` (query, optional; values: `asc`, `desc`) | List the WTA coach directory |
| `countries` | `countries` | `wta.countries` | `GET /wta/countries` | — | Discover WTA ranking country and region codes |
| `matchPointByPoint` | `match_point_by_point` | `wta.match_point_by_point` | `GET /wta/tournaments/{group_id}/{year}/matches/{match_id}/point-by-point` | `group_id` (path, required), `year` (path, required), `match_id` (path, required) | Read the point-by-point record of one WTA match |
| `matchStates` | `match_states` | `wta.match_states` | `GET /wta/match-states` | — | Discover WTA match-feed state selectors |
| `matchStats` | `match_stats` | `wta.match_stats` | `GET /wta/tournaments/{group_id}/{year}/matches/{match_id}/stats` | `group_id` (path, required), `year` (path, required), `match_id` (path, required) | Read the per-set statistics of one WTA match |
| `player` | `player` | `wta.player` | `GET /wta/players/{id}` | `id` (path, required) | Get a WTA player's identity |
| `playerDetailed` | `player_detailed` | `wta.player_detailed` | `GET /wta/players/{id}/detailed` | `id` (path, required) | Get a WTA player's full profile |
| `playerHeadToHead` | `player_head_to_head` | `wta.player_head_to_head` | `GET /wta/players/{id}/head-to-head/{opponent_id}` | `id` (path, required), `opponent_id` (path, required), `sort` (query, optional; values: `asc`, `desc`), `surface` (query, optional; values: `hard`, `clay`, `grass`, `carpet`), `finals_only` (query, optional) | Get the WTA head-to-head of two players |
| `playerMatches` | `player_matches` | `wta.player_matches` | `GET /wta/players/{id}/matches` | `id` (path, required), `page` (query, optional), `page_size` (query, optional), `sort` (query, optional; values: `asc`, `desc`), `type` (query, optional; values: `S`, `D`), `year` (query, optional), `tournament_group_id` (query, optional), `surface` (query, optional; values: `hard`, `clay`, `grass`, `carpet`), `finals_only` (query, optional) | Get a WTA player's match history |
| `playerPerformance` | `player_performance` | `wta.player_performance` | `GET /wta/players/{id}/performance` | `id` (path, required) | Get a WTA player's performance summary |
| `playerRankingHistory` | `player_ranking_history` | `wta.player_ranking_history` | `GET /wta/players/{id}/ranking-history` | `id` (path, required), `from` (query, optional), `to` (query, optional), `aggregation` (query, optional; values: `weekly`, `yearly`, `yearlyTopRank`) | Get a WTA player's ranking history |
| `playerRecords` | `player_records` | `wta.player_records` | `GET /wta/players/{id}/records` | `id` (path, required), `type` (query, optional; values: `S`, `D`), `surface` (query, optional; values: `hard`, `clay`, `grass`, `carpet`), `level` (query, optional; values: `Grand Slam`, `WTA 1000`, `WTA 500`, `WTA 250`, `WTA 125`, `Finals`, `Other`) | Get a WTA player's career records |
| `playerSearch` | `player_search` | `wta.player_search` | `GET /wta/players/search` | `q` (query, optional), `nationality` (query, optional), `sort` (query, optional; values: `asc`, `desc`), `page` (query, optional), `page_size` (query, optional) | Search the WTA player directory |
| `playerTournamentGroups` | `player_tournament_groups` | `wta.player_tournament_groups` | `GET /wta/players/{id}/tournament-groups` | `id` (path, required), `year` (query, optional) | List the WTA tournaments a player has played |
| `playerYear` | `player_year` | `wta.player_year` | `GET /wta/players/{id}/year/{year}` | `id` (path, required), `year` (path, required), `surface` (query, optional; values: `hard`, `clay`, `grass`), `finals_only` (query, optional) | Get a WTA player's season statistics |
| `rankings` | `rankings` | `wta.rankings` | `GET /wta/rankings/{view}` | `view` (path, required; values: `singles`, `doubles`, `race-singles`, `race-doubles`), `country` (query, optional), `at` (query, optional), `type` (query, optional; values: `rankSingles`, `rankDoubles`, `RankChampSingles`, `LastName`, `BirthDate`, `TournCountSingles`, `TournCountDoubles`, `TournCountChamps`, `PointsSingles`, `PointsDoubles`, `PointsChamps`, `rank`, `points`), `sort` (query, optional; values: `asc`, `desc`), `page` (query, optional), `page_size` (query, optional) | Get WTA player or team rankings |
| `seasonStats` | `season_stats` | `wta.season_stats` | `GET /wta/season-stats/{year}/{metric}` | `year` (path, required), `metric` (path, required; values: `Current_Rank`, `MatchCount`, `Aces`, `Double_Faults`, `first_serve_percent`, `first_serve_won_percent`, `second_serve_won_percent`, `service_points_won_percent`, `breakpoint_saved_percent`, `service_games_won_percent`, `first_return_percent`, `second_return_percent`, `return_games_won_percent`, `breakpoint_converted_percent`, `return_points_won_percent`), `page` (query, optional), `page_size` (query, optional), `sort` (query, optional; values: `asc`, `desc`) | Read a WTA season statistics table |
| `seasonStatsOptions` | `season_stats_options` | `wta.season_stats_options` | `GET /wta/season-stats/options` | — | Discover WTA season statistics options |
| `tournament` | `tournament` | `wta.tournament` | `GET /wta/tournaments/{group_id}/{year}` | `group_id` (path, required), `year` (path, required) | Read a WTA tournament season |
| `tournamentDraws` | `tournament_draws` | `wta.tournament_draws` | `GET /wta/tournaments/{group_id}/{year}/draws` | `group_id` (path, required), `year` (path, required) | Read a WTA tournament draw resource |
| `tournamentMatches` | `tournament_matches` | `wta.tournament_matches` | `GET /wta/tournaments/{group_id}/{year}/matches` | `group_id` (path, required), `year` (path, required), `states` (query, optional) | Read a WTA tournament match-feed snapshot |
| `tournamentOrderOfPlay` | `tournament_order_of_play` | `wta.tournament_order_of_play` | `GET /wta/tournaments/{group_id}/{year}/order-of-play` | `group_id` (path, required), `year` (path, required) | Read a WTA tournament order of play |
| `tournamentPlayers` | `tournament_players` | `wta.tournament_players` | `GET /wta/tournaments/{group_id}/{year}/players` | `group_id` (path, required), `year` (path, required) | Read a WTA tournament's published entry list |
| `tournaments` | `tournaments` | `wta.tournaments` | `GET /wta/tournaments` | `season` (query, optional), `from` (query, optional), `to` (query, optional), `page_size` (query, optional), `level` (query, optional; values: `WTA 500`, `WTA 250`, `Grand Slam`, `WTA 1000`, `Finals`, `International`, `Premier`, `Premier 5`, `Premier Mandatory`, `ITF`, `WTA 125`), `surface` (query, optional; values: `Hard`, `Clay`, `Grass`, `Carpet`), `page` (query, optional) | Get WTA tournament calendar events |
| `tournamentSeasons` | `tournament_seasons` | `wta.tournament_seasons` | `GET /wta/tournament-seasons` | — | Discover WTA tournament calendar seasons |
| `tournamentStandings` | `tournament_standings` | `wta.tournament_standings` | `GET /wta/tournaments/{group_id}/{year}/standings` | `group_id` (path, required), `year` (path, required) | Read a WTA tournament's group-stage standings resource |
| `tournamentWinners` | `tournament_winners` | `wta.tournament_winners` | `GET /wta/tournaments/{group_id}/winners` | `group_id` (path, required), `year` (query, optional) | List a WTA tournament's champions by season |

## Client forms

- JavaScript: import `WTAClient` (also exported as `Client`) from `@crawlora-org/wta`; use `new WTAClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `WTAClient` (also exported as `Client`) from `crawlora_wta`; use `with WTAClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncWTAClient`, used with `async with` and `await`.
- Rust: add `crawlora-wta` with Cargo; import `Client` and the generated operation parameter struct, then call `client.wta.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-wta/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
