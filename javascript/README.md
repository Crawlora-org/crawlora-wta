# @crawlora-org/wta — WTA API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted WTA API.
It exposes 28 API endpoints for tennis rankings, tournament schedules and draws, match statistics, and player records through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-javascript-homepage). It does not run a browser or scrape WTA locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by WTA or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-javascript-pricing)

## Install

```sh
npm install @crawlora-org/wta
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { WTAClient } from "@crawlora-org/wta";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new WTAClient({ apiKey });
const result1 = await client.playerSearch({ q: "Swiatek", page_size: 3 });
console.log(result1);
const result2 = await client.rankings({ view: "singles", page_size: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `WTAClient`. Operation
methods are available directly in camelCase and through the `wta`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-wta/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-wta/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported WTA API endpoints

This package exposes each route below as a direct method and through the `wta` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-wta/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
