# WTA clients for Crawlora

Official Crawlora client packages for the hosted WTA API. Access 28 API endpoints covering tennis rankings, tournament schedules and draws, match statistics, and player records from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape WTA locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by WTA or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/wta`](javascript/README.md)
- Python: [`crawlora-wta`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-wta`](go.mod)
- Ruby: [`crawlora-wta`](ruby/README.md)
- Java: [`net.crawlora:crawlora-wta:0.1.0`](java/README.md)
- PHP: [`crawlora/wta`](php/README.md)
- Rust: [`crawlora-wta`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 28 selected public WTA API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/wta/coaches` | `wta-coaches` | List the WTA coach directory |
| `GET` | `/wta/coaches/{id}` | `wta-coach` | Get a WTA coach profile |
| `GET` | `/wta/countries` | `wta-countries` | Discover WTA ranking country and region codes |
| `GET` | `/wta/match-states` | `wta-match-states` | Discover WTA match-feed state selectors |
| `GET` | `/wta/players/search` | `wta-player-search` | Search the WTA player directory |
| `GET` | `/wta/players/{id}` | `wta-player` | Get a WTA player's identity |
| `GET` | `/wta/players/{id}/detailed` | `wta-player-detailed` | Get a WTA player's full profile |
| `GET` | `/wta/players/{id}/head-to-head/{opponent_id}` | `wta-player-head-to-head` | Get the WTA head-to-head of two players |
| `GET` | `/wta/players/{id}/matches` | `wta-player-matches` | Get a WTA player's match history |
| `GET` | `/wta/players/{id}/performance` | `wta-player-performance` | Get a WTA player's performance summary |
| `GET` | `/wta/players/{id}/ranking-history` | `wta-player-ranking-history` | Get a WTA player's ranking history |
| `GET` | `/wta/players/{id}/records` | `wta-player-records` | Get a WTA player's career records |
| `GET` | `/wta/players/{id}/tournament-groups` | `wta-player-tournament-groups` | List the WTA tournaments a player has played |
| `GET` | `/wta/players/{id}/year/{year}` | `wta-player-year` | Get a WTA player's season statistics |
| `GET` | `/wta/rankings/{view}` | `wta-rankings` | Get WTA player or team rankings |
| `GET` | `/wta/season-stats/options` | `wta-season-stats-options` | Discover WTA season statistics options |
| `GET` | `/wta/season-stats/{year}/{metric}` | `wta-season-stats` | Read a WTA season statistics table |
| `GET` | `/wta/tournament-seasons` | `wta-tournament-seasons` | Discover WTA tournament calendar seasons |
| `GET` | `/wta/tournaments` | `wta-tournaments` | Get WTA tournament calendar events |
| `GET` | `/wta/tournaments/{group_id}/winners` | `wta-tournament-winners` | List a WTA tournament's champions by season |
| `GET` | `/wta/tournaments/{group_id}/{year}` | `wta-tournament` | Read a WTA tournament season |
| `GET` | `/wta/tournaments/{group_id}/{year}/draws` | `wta-tournament-draws` | Read a WTA tournament draw resource |
| `GET` | `/wta/tournaments/{group_id}/{year}/matches` | `wta-tournament-matches` | Read a WTA tournament match-feed snapshot |
| `GET` | `/wta/tournaments/{group_id}/{year}/matches/{match_id}/point-by-point` | `wta-match-point-by-point` | Read the point-by-point record of one WTA match |
| `GET` | `/wta/tournaments/{group_id}/{year}/matches/{match_id}/stats` | `wta-match-stats` | Read the per-set statistics of one WTA match |
| `GET` | `/wta/tournaments/{group_id}/{year}/order-of-play` | `wta-tournament-order-of-play` | Read a WTA tournament order of play |
| `GET` | `/wta/tournaments/{group_id}/{year}/players` | `wta-tournament-players` | Read a WTA tournament's published entry list |
| `GET` | `/wta/tournaments/{group_id}/{year}/standings` | `wta-tournament-standings` | Read a WTA tournament's group-stage standings resource |

## License

MIT. See [LICENSE](LICENSE).
