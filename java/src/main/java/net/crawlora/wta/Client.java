package net.crawlora.wta;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the WTA endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 28;
    public static final List<String> OPERATION_IDS = List.of(
            "wta-coach",
            "wta-coaches",
            "wta-countries",
            "wta-match-point-by-point",
            "wta-match-states",
            "wta-match-stats",
            "wta-player",
            "wta-player-detailed",
            "wta-player-head-to-head",
            "wta-player-matches",
            "wta-player-performance",
            "wta-player-ranking-history",
            "wta-player-records",
            "wta-player-search",
            "wta-player-tournament-groups",
            "wta-player-year",
            "wta-rankings",
            "wta-season-stats",
            "wta-season-stats-options",
            "wta-tournament",
            "wta-tournament-draws",
            "wta-tournament-matches",
            "wta-tournament-order-of-play",
            "wta-tournament-players",
            "wta-tournament-seasons",
            "wta-tournament-standings",
            "wta-tournament-winners",
            "wta-tournaments"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("wta-coaches", new Operation("wta-coaches", "GET", "/wta/coaches", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv"))), List.of("application/json")));
        operations.put("wta-coach", new Operation("wta-coach", "GET", "/wta/coaches/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-countries", new Operation("wta-countries", "GET", "/wta/countries", Map.of(), List.of("application/json")));
        operations.put("wta-match-states", new Operation("wta-match-states", "GET", "/wta/match-states", Map.of(), List.of("application/json")));
        operations.put("wta-player-search", new Operation("wta-player-search", "GET", "/wta/players/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("nationality", new Param("nationality", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-player", new Operation("wta-player", "GET", "/wta/players/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-player-detailed", new Operation("wta-player-detailed", "GET", "/wta/players/{id}/detailed", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-player-head-to-head", new Operation("wta-player-head-to-head", "GET", "/wta/players/{id}/head-to-head/{opponent_id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("opponent_id", new Param("opponent_id", "path", true, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("surface", new Param("surface", "query", false, "string", List.of("hard", "clay", "grass", "carpet"), "csv")), Map.entry("finals_only", new Param("finals_only", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-player-matches", new Operation("wta-player-matches", "GET", "/wta/players/{id}/matches", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("S", "D"), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("tournament_group_id", new Param("tournament_group_id", "query", false, "integer", List.of(), "csv")), Map.entry("surface", new Param("surface", "query", false, "string", List.of("hard", "clay", "grass", "carpet"), "csv")), Map.entry("finals_only", new Param("finals_only", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-player-performance", new Operation("wta-player-performance", "GET", "/wta/players/{id}/performance", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-player-ranking-history", new Operation("wta-player-ranking-history", "GET", "/wta/players/{id}/ranking-history", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("aggregation", new Param("aggregation", "query", false, "array", List.of("weekly", "yearly", "yearlyTopRank"), "csv"))), List.of("application/json")));
        operations.put("wta-player-records", new Operation("wta-player-records", "GET", "/wta/players/{id}/records", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("S", "D"), "csv")), Map.entry("surface", new Param("surface", "query", false, "string", List.of("hard", "clay", "grass", "carpet"), "csv")), Map.entry("level", new Param("level", "query", false, "string", List.of("Grand Slam", "WTA 1000", "WTA 500", "WTA 250", "WTA 125", "Finals", "Other"), "csv"))), List.of("application/json")));
        operations.put("wta-player-tournament-groups", new Operation("wta-player-tournament-groups", "GET", "/wta/players/{id}/tournament-groups", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-player-year", new Operation("wta-player-year", "GET", "/wta/players/{id}/year/{year}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv")), Map.entry("surface", new Param("surface", "query", false, "string", List.of("hard", "clay", "grass"), "csv")), Map.entry("finals_only", new Param("finals_only", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-rankings", new Operation("wta-rankings", "GET", "/wta/rankings/{view}", Map.ofEntries(Map.entry("view", new Param("view", "path", true, "string", List.of("singles", "doubles", "race-singles", "race-doubles"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("at", new Param("at", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("rankSingles", "rankDoubles", "RankChampSingles", "LastName", "BirthDate", "TournCountSingles", "TournCountDoubles", "TournCountChamps", "PointsSingles", "PointsDoubles", "PointsChamps", "rank", "points"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-season-stats-options", new Operation("wta-season-stats-options", "GET", "/wta/season-stats/options", Map.of(), List.of("application/json")));
        operations.put("wta-season-stats", new Operation("wta-season-stats", "GET", "/wta/season-stats/{year}/{metric}", Map.ofEntries(Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv")), Map.entry("metric", new Param("metric", "path", true, "string", List.of("Current_Rank", "MatchCount", "Aces", "Double_Faults", "first_serve_percent", "first_serve_won_percent", "second_serve_won_percent", "service_points_won_percent", "breakpoint_saved_percent", "service_games_won_percent", "first_return_percent", "second_return_percent", "return_games_won_percent", "breakpoint_converted_percent", "return_points_won_percent"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("asc", "desc"), "csv"))), List.of("application/json")));
        operations.put("wta-tournament-seasons", new Operation("wta-tournament-seasons", "GET", "/wta/tournament-seasons", Map.of(), List.of("application/json")));
        operations.put("wta-tournaments", new Operation("wta-tournaments", "GET", "/wta/tournaments", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("level", new Param("level", "query", false, "array", List.of("WTA 500", "WTA 250", "Grand Slam", "WTA 1000", "Finals", "International", "Premier", "Premier 5", "Premier Mandatory", "ITF", "WTA 125"), "csv")), Map.entry("surface", new Param("surface", "query", false, "array", List.of("Hard", "Clay", "Grass", "Carpet"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-tournament-winners", new Operation("wta-tournament-winners", "GET", "/wta/tournaments/{group_id}/winners", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-tournament", new Operation("wta-tournament", "GET", "/wta/tournaments/{group_id}/{year}", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-tournament-draws", new Operation("wta-tournament-draws", "GET", "/wta/tournaments/{group_id}/{year}/draws", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-tournament-matches", new Operation("wta-tournament-matches", "GET", "/wta/tournaments/{group_id}/{year}/matches", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv")), Map.entry("states", new Param("states", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-match-point-by-point", new Operation("wta-match-point-by-point", "GET", "/wta/tournaments/{group_id}/{year}/matches/{match_id}/point-by-point", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv")), Map.entry("match_id", new Param("match_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-match-stats", new Operation("wta-match-stats", "GET", "/wta/tournaments/{group_id}/{year}/matches/{match_id}/stats", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv")), Map.entry("match_id", new Param("match_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-tournament-order-of-play", new Operation("wta-tournament-order-of-play", "GET", "/wta/tournaments/{group_id}/{year}/order-of-play", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-tournament-players", new Operation("wta-tournament-players", "GET", "/wta/tournaments/{group_id}/{year}/players", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("wta-tournament-standings", new Operation("wta-tournament-standings", "GET", "/wta/tournaments/{group_id}/{year}/standings", Map.ofEntries(Map.entry("group_id", new Param("group_id", "path", true, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown WTA operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object coaches(Map<String, ?> params) { return request("wta-coaches", params); }
    public Object coach(Map<String, ?> params) { return request("wta-coach", params); }
    public Object countries(Map<String, ?> params) { return request("wta-countries", params); }
    public Object matchStates(Map<String, ?> params) { return request("wta-match-states", params); }
    public Object playerSearch(Map<String, ?> params) { return request("wta-player-search", params); }
    public Object player(Map<String, ?> params) { return request("wta-player", params); }
    public Object playerDetailed(Map<String, ?> params) { return request("wta-player-detailed", params); }
    public Object playerHeadToHead(Map<String, ?> params) { return request("wta-player-head-to-head", params); }
    public Object playerMatches(Map<String, ?> params) { return request("wta-player-matches", params); }
    public Object playerPerformance(Map<String, ?> params) { return request("wta-player-performance", params); }
    public Object playerRankingHistory(Map<String, ?> params) { return request("wta-player-ranking-history", params); }
    public Object playerRecords(Map<String, ?> params) { return request("wta-player-records", params); }
    public Object playerTournamentGroups(Map<String, ?> params) { return request("wta-player-tournament-groups", params); }
    public Object playerYear(Map<String, ?> params) { return request("wta-player-year", params); }
    public Object rankings(Map<String, ?> params) { return request("wta-rankings", params); }
    public Object seasonStatsOptions(Map<String, ?> params) { return request("wta-season-stats-options", params); }
    public Object seasonStats(Map<String, ?> params) { return request("wta-season-stats", params); }
    public Object tournamentSeasons(Map<String, ?> params) { return request("wta-tournament-seasons", params); }
    public Object tournaments(Map<String, ?> params) { return request("wta-tournaments", params); }
    public Object tournamentWinners(Map<String, ?> params) { return request("wta-tournament-winners", params); }
    public Object tournament(Map<String, ?> params) { return request("wta-tournament", params); }
    public Object tournamentDraws(Map<String, ?> params) { return request("wta-tournament-draws", params); }
    public Object tournamentMatches(Map<String, ?> params) { return request("wta-tournament-matches", params); }
    public Object matchPointByPoint(Map<String, ?> params) { return request("wta-match-point-by-point", params); }
    public Object matchStats(Map<String, ?> params) { return request("wta-match-stats", params); }
    public Object tournamentOrderOfPlay(Map<String, ?> params) { return request("wta-tournament-order-of-play", params); }
    public Object tournamentPlayers(Map<String, ?> params) { return request("wta-tournament-players", params); }
    public Object tournamentStandings(Map<String, ?> params) { return request("wta-tournament-standings", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
