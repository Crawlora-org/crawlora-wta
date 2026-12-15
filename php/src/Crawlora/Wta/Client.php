<?php

declare(strict_types=1);

namespace Crawlora\Wta;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'wta';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 28;
    public const OPERATION_IDS = ["wta-coach", "wta-coaches", "wta-countries", "wta-match-point-by-point", "wta-match-states", "wta-match-stats", "wta-player", "wta-player-detailed", "wta-player-head-to-head", "wta-player-matches", "wta-player-performance", "wta-player-ranking-history", "wta-player-records", "wta-player-search", "wta-player-tournament-groups", "wta-player-year", "wta-rankings", "wta-season-stats", "wta-season-stats-options", "wta-tournament", "wta-tournament-draws", "wta-tournament-matches", "wta-tournament-order-of-play", "wta-tournament-players", "wta-tournament-seasons", "wta-tournament-standings", "wta-tournament-winners", "wta-tournaments"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"wta-coach": {"bodyParam": null, "bodyRequired": false, "id": "wta-coach", "method": "GET", "params": [{"description": "Native coach ID from the coach directory", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 4199079}], "path": "/wta/coaches/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-coaches": {"bodyParam": null, "bodyRequired": false, "id": "wta-coaches", "method": "GET", "params": [{"default": 0, "description": "Zero-based native page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 10, "description": "Native page size", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}, {"default": "asc", "description": "Last-name order", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}], "path": "/wta/coaches", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "wta-countries": {"bodyParam": null, "bodyRequired": false, "id": "wta-countries", "method": "GET", "params": [], "path": "/wta/countries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-match-point-by-point": {"bodyParam": null, "bodyRequired": false, "id": "wta-match-point-by-point", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}, {"description": "Native match ID such as LS010 from the tournament matches feed MatchID field", "in": "path", "name": "match_id", "required": true, "type": "string"}], "path": "/wta/tournaments/{group_id}/{year}/matches/{match_id}/point-by-point", "pathParams": ["group_id", "year", "match_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-match-states": {"bodyParam": null, "bodyRequired": false, "id": "wta-match-states", "method": "GET", "params": [], "path": "/wta/match-states", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-match-stats": {"bodyParam": null, "bodyRequired": false, "id": "wta-match-stats", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}, {"description": "Native match ID such as LS010 from the tournament matches feed MatchID field", "in": "path", "name": "match_id", "required": true, "type": "string"}], "path": "/wta/tournaments/{group_id}/{year}/matches/{match_id}/stats", "pathParams": ["group_id", "year", "match_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-player": {"bodyParam": null, "bodyRequired": false, "id": "wta-player", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}], "path": "/wta/players/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-player-detailed": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-detailed", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}], "path": "/wta/players/{id}/detailed", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-player-head-to-head": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-head-to-head", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Native WTA player ID of the opponent", "in": "path", "name": "opponent_id", "required": true, "type": "integer", "x-example": 326408}, {"default": "asc", "description": "Meeting order", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Surface filter", "enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"description": "true counts only meetings in finals", "in": "query", "name": "finals_only", "type": "boolean"}], "path": "/wta/players/{id}/head-to-head/{opponent_id}", "pathParams": ["id", "opponent_id"], "produces": ["application/json"], "queryParams": [{"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"in": "query", "name": "finals_only", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "wta-player-matches": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-matches", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"default": 0, "description": "Zero-based native page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 10, "description": "Native page size", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}, {"default": "asc", "description": "Date order", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Singles or doubles", "enum": ["S", "D"], "in": "query", "name": "type", "type": "string"}, {"description": "Four-digit season filter", "in": "query", "name": "year", "type": "integer", "x-example": 2025}, {"description": "Tournament group ID from tournament-groups or the calendar", "in": "query", "name": "tournament_group_id", "type": "integer", "x-example": 808}, {"description": "Surface filter", "enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"description": "true returns finals only", "in": "query", "name": "finals_only", "type": "boolean"}], "path": "/wta/players/{id}/matches", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["S", "D"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "tournament_group_id", "type": "integer"}, {"enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"in": "query", "name": "finals_only", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "wta-player-performance": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-performance", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}], "path": "/wta/players/{id}/performance", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-player-ranking-history": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-ranking-history", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Inclusive YYYY-MM-DD start", "in": "query", "name": "from", "type": "string", "x-example": "2025-01-01"}, {"description": "Inclusive YYYY-MM-DD end", "in": "query", "name": "to", "type": "string", "x-example": "2025-12-31"}, {"collectionFormat": "csv", "description": "Unique comma-separated native aggregations; omitted fills all three", "in": "query", "items": {"enum": ["weekly", "yearly", "yearlyTopRank"], "type": "string"}, "name": "aggregation", "type": "array"}], "path": "/wta/players/{id}/ranking-history", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"collectionFormat": "csv", "enum": ["weekly", "yearly", "yearlyTopRank"], "in": "query", "name": "aggregation", "type": "array"}], "security": ["ApiKeyAuth"]}, "wta-player-records": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-records", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Singles or doubles; omitted combines both", "enum": ["S", "D"], "in": "query", "name": "type", "type": "string"}, {"description": "Surface filter", "enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"description": "Native tournament level", "enum": ["Grand Slam", "WTA 1000", "WTA 500", "WTA 250", "WTA 125", "Finals", "Other"], "in": "query", "name": "level", "type": "string"}], "path": "/wta/players/{id}/records", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["S", "D"], "in": "query", "name": "type", "type": "string"}, {"enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"enum": ["Grand Slam", "WTA 1000", "WTA 500", "WTA 250", "WTA 125", "Finals", "Other"], "in": "query", "name": "level", "type": "string"}], "security": ["ApiKeyAuth"]}, "wta-player-search": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-search", "method": "GET", "params": [{"description": "Player name text, e.g. Sabalenka; sent to the source as name", "in": "query", "name": "q", "type": "string", "x-example": "Sabalenka"}, {"description": "WTA country code from /wta/countries; ALL omits the filter", "in": "query", "name": "nationality", "type": "string", "x-example": "BLR"}, {"default": "asc", "description": "Last-name order", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"default": 0, "description": "Zero-based native page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 10, "description": "Native page size", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/wta/players/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "nationality", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "wta-player-tournament-groups": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-tournament-groups", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Four-digit season filter", "in": "query", "name": "year", "type": "integer", "x-example": 2025}], "path": "/wta/players/{id}/tournament-groups", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "wta-player-year": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-year", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Four-digit season", "in": "path", "name": "year", "required": true, "type": "integer", "x-example": 2025}, {"description": "Surface filter", "enum": ["hard", "clay", "grass"], "in": "query", "name": "surface", "type": "string"}, {"description": "true restricts the statistics to finals", "in": "query", "name": "finals_only", "type": "boolean"}], "path": "/wta/players/{id}/year/{year}", "pathParams": ["id", "year"], "produces": ["application/json"], "queryParams": [{"enum": ["hard", "clay", "grass"], "in": "query", "name": "surface", "type": "string"}, {"in": "query", "name": "finals_only", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "wta-rankings": {"bodyParam": null, "bodyRequired": false, "id": "wta-rankings", "method": "GET", "params": [{"description": "Native ranking view", "enum": ["singles", "doubles", "race-singles", "race-doubles"], "in": "path", "name": "view", "required": true, "type": "string", "x-example": "singles"}, {"description": "WTA code from country discovery; player views only; ALL omits nationality", "in": "query", "name": "country", "type": "string"}, {"description": "Requested date YYYY-MM-DD; player views only; omission uses latest publication", "in": "query", "name": "at", "type": "string"}, {"description": "Native sort key; supported values depend on view", "enum": ["rankSingles", "rankDoubles", "RankChampSingles", "LastName", "BirthDate", "TournCountSingles", "TournCountDoubles", "TournCountChamps", "PointsSingles", "PointsDoubles", "PointsChamps", "rank", "points"], "in": "query", "name": "type", "type": "string"}, {"description": "Sort direction; defaults to asc for players or desc for teams", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"default": 0, "description": "Zero-based native page; page * page_size must stay below 5000", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 50, "description": "API page size, 1 to 50", "in": "query", "name": "page_size", "type": "integer"}], "path": "/wta/rankings/{view}", "pathParams": ["view"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "at", "type": "string"}, {"enum": ["rankSingles", "rankDoubles", "RankChampSingles", "LastName", "BirthDate", "TournCountSingles", "TournCountDoubles", "TournCountChamps", "PointsSingles", "PointsDoubles", "PointsChamps", "rank", "points"], "in": "query", "name": "type", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "wta-season-stats": {"bodyParam": null, "bodyRequired": false, "id": "wta-season-stats", "method": "GET", "params": [{"description": "Native statistics year from season-stats/options", "in": "path", "name": "year", "required": true, "type": "integer"}, {"description": "Native statistic used to order the full table", "enum": ["Current_Rank", "MatchCount", "Aces", "Double_Faults", "first_serve_percent", "first_serve_won_percent", "second_serve_won_percent", "service_points_won_percent", "breakpoint_saved_percent", "service_games_won_percent", "first_return_percent", "second_return_percent", "return_games_won_percent", "breakpoint_converted_percent", "return_points_won_percent"], "in": "path", "name": "metric", "required": true, "type": "string"}, {"default": 0, "description": "Native zero-based page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 20, "description": "Native pageSize; bounded to 1..100", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}, {"default": "asc", "description": "Native direction", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}], "path": "/wta/season-stats/{year}/{metric}", "pathParams": ["year", "metric"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "wta-season-stats-options": {"bodyParam": null, "bodyRequired": false, "id": "wta-season-stats-options", "method": "GET", "params": [], "path": "/wta/season-stats/options", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}], "path": "/wta/tournaments/{group_id}/{year}", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-draws": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-draws", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}], "path": "/wta/tournaments/{group_id}/{year}/draws", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-matches": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-matches", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}, {"description": "Unique comma-separated native query states U,L,C; omit for the source default", "in": "query", "name": "states", "type": "string"}], "path": "/wta/tournaments/{group_id}/{year}/matches", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "states", "type": "string"}], "security": ["ApiKeyAuth"]}, "wta-tournament-order-of-play": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-order-of-play", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}], "path": "/wta/tournaments/{group_id}/{year}/order-of-play", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-players": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-players", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}], "path": "/wta/tournaments/{group_id}/{year}/players", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-seasons": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-seasons", "method": "GET", "params": [], "path": "/wta/tournament-seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-standings": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-standings", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer", "x-example": 808}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer", "x-example": 2026}], "path": "/wta/tournaments/{group_id}/{year}/standings", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-winners": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-winners", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer", "x-example": 808}, {"description": "Four-digit season filter", "in": "query", "name": "year", "type": "integer", "x-example": 2025}], "path": "/wta/tournaments/{group_id}/winners", "pathParams": ["group_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "wta-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournaments", "method": "GET", "params": [{"description": "Season from discovery; mutually exclusive with from/to", "in": "query", "name": "season", "type": "integer"}, {"description": "Inclusive YYYY-MM-DD start, required with to when season omitted", "in": "query", "name": "from", "type": "string"}, {"description": "Inclusive YYYY-MM-DD end, required with from when season omitted", "in": "query", "name": "to", "type": "string"}, {"default": 100, "description": "Positive native page size, default100; source caps at100", "in": "query", "name": "page_size", "type": "integer"}, {"collectionFormat": "csv", "description": "Native season-specific levels, comma-separated OR", "in": "query", "items": {"enum": ["WTA 500", "WTA 250", "Grand Slam", "WTA 1000", "Finals", "International", "Premier", "Premier 5", "Premier Mandatory", "ITF", "WTA 125"], "type": "string"}, "name": "level", "type": "array"}, {"collectionFormat": "csv", "description": "Native court surfaces, comma-separated OR", "in": "query", "items": {"enum": ["Hard", "Clay", "Grass", "Carpet"], "type": "string"}, "name": "surface", "type": "array"}, {"default": 0, "description": "Zero-based native page", "in": "query", "name": "page", "type": "integer"}], "path": "/wta/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "page_size", "type": "integer"}, {"collectionFormat": "csv", "enum": ["WTA 500", "WTA 250", "Grand Slam", "WTA 1000", "Finals", "International", "Premier", "Premier 5", "Premier Mandatory", "ITF", "WTA 125"], "in": "query", "name": "level", "type": "array"}, {"collectionFormat": "csv", "enum": ["Hard", "Clay", "Grass", "Carpet"], "in": "query", "name": "surface", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-wta-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function coaches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-coaches", $params, $responseType);
    }
    public function coach(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-coach", $params, $responseType);
    }
    public function countries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-countries", $params, $responseType);
    }
    public function match_states(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-match-states", $params, $responseType);
    }
    public function player_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-search", $params, $responseType);
    }
    public function player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player", $params, $responseType);
    }
    public function player_detailed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-detailed", $params, $responseType);
    }
    public function player_head_to_head(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-head-to-head", $params, $responseType);
    }
    public function player_matches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-matches", $params, $responseType);
    }
    public function player_performance(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-performance", $params, $responseType);
    }
    public function player_ranking_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-ranking-history", $params, $responseType);
    }
    public function player_records(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-records", $params, $responseType);
    }
    public function player_tournament_groups(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-tournament-groups", $params, $responseType);
    }
    public function player_year(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-player-year", $params, $responseType);
    }
    public function rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-rankings", $params, $responseType);
    }
    public function season_stats_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-season-stats-options", $params, $responseType);
    }
    public function season_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-season-stats", $params, $responseType);
    }
    public function tournament_seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournament-seasons", $params, $responseType);
    }
    public function tournaments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournaments", $params, $responseType);
    }
    public function tournament_winners(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournament-winners", $params, $responseType);
    }
    public function tournament(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournament", $params, $responseType);
    }
    public function tournament_draws(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournament-draws", $params, $responseType);
    }
    public function tournament_matches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournament-matches", $params, $responseType);
    }
    public function match_point_by_point(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-match-point-by-point", $params, $responseType);
    }
    public function match_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-match-stats", $params, $responseType);
    }
    public function tournament_order_of_play(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournament-order-of-play", $params, $responseType);
    }
    public function tournament_players(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournament-players", $params, $responseType);
    }
    public function tournament_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("wta-tournament-standings", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
