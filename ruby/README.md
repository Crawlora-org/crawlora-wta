# Crawlora WTA API client for Ruby (`crawlora-wta`)

This Ruby gem calls Crawlora's hosted WTA API at `https://api.crawlora.net/api/v1`. It exposes 28 endpoints covering tennis rankings, tournament schedules and draws, match statistics, and player records; it does not call or scrape WTA directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-pricing)

## Install

```ruby
gem "crawlora-wta"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/wta"

client = Crawlora::Wta::Client.new
result = client.request("wta-player-search", JSON.parse("{\"q\": \"Swiatek\", \"page_size\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 28 API operations.

```ruby
client = Crawlora::Wta::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported WTA API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-wta/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-wta) for account setup, the API operation reference, and release history.
