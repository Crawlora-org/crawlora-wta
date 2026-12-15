# Crawlora WTA API client for Java

The official Java client for Crawlora's hosted WTA API. It exposes 28 endpoints covering tennis rankings, tournament schedules and draws, match statistics, and player records. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-wta</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-java-console) to get an API key.

```java
import net.crawlora.wta.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.playerSearch(Map.ofEntries(Map.entry("q", "Swiatek"), Map.entry("page_size", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported WTA API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-wta/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-wta)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=wta-java-api-docs)
