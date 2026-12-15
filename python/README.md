# crawlora-wta — WTA API client for Python

Python client for Crawlora's hosted WTA API. It exposes 28 API endpoints covering tennis rankings, tournament schedules and draws, match statistics, and player records. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-python-homepage); the package does not run a browser or scrape
WTA locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
WTA or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-python-pricing)

## Install

```sh
python -m pip install crawlora-wta
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_wta import WTAClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with WTAClient(api_key=api_key) as client:
    result_1 = client.player_search(q='Swiatek', page_size=3)
    print(result_1)
    result_2 = client.rankings(view='singles', page_size=3)
    print(result_2)
```

The package also exports `Client` as an alias for `WTAClient`. Operation
methods are available directly in snake_case and through the `wta`
group. The async package client is `AsyncWTAClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-wta/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-wta/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_wta import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.player_search(q='Swiatek', page_size=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-wta/blob/main/examples/python.py) for a complete usage example.

## Supported WTA API endpoints

This package exposes every route below through direct snake_case methods and the `wta` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-wta/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
