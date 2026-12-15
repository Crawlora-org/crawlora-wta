require "json"
require "net/http"
require "uri"

module Crawlora
  module Wta
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"wta-coach": {"bodyParam": null, "bodyRequired": false, "id": "wta-coach", "method": "GET", "params": [{"description": "Native coach ID from the coach directory", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 4199079}], "path": "/wta/coaches/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-coaches": {"bodyParam": null, "bodyRequired": false, "id": "wta-coaches", "method": "GET", "params": [{"default": 0, "description": "Zero-based native page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 10, "description": "Native page size", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}, {"default": "asc", "description": "Last-name order", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}], "path": "/wta/coaches", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "wta-countries": {"bodyParam": null, "bodyRequired": false, "id": "wta-countries", "method": "GET", "params": [], "path": "/wta/countries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-match-point-by-point": {"bodyParam": null, "bodyRequired": false, "id": "wta-match-point-by-point", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}, {"description": "Native match ID such as LS010 from the tournament matches feed MatchID field", "in": "path", "name": "match_id", "required": true, "type": "string"}], "path": "/wta/tournaments/{group_id}/{year}/matches/{match_id}/point-by-point", "pathParams": ["group_id", "year", "match_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-match-states": {"bodyParam": null, "bodyRequired": false, "id": "wta-match-states", "method": "GET", "params": [], "path": "/wta/match-states", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-match-stats": {"bodyParam": null, "bodyRequired": false, "id": "wta-match-stats", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}, {"description": "Native match ID such as LS010 from the tournament matches feed MatchID field", "in": "path", "name": "match_id", "required": true, "type": "string"}], "path": "/wta/tournaments/{group_id}/{year}/matches/{match_id}/stats", "pathParams": ["group_id", "year", "match_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-player": {"bodyParam": null, "bodyRequired": false, "id": "wta-player", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}], "path": "/wta/players/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-player-detailed": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-detailed", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}], "path": "/wta/players/{id}/detailed", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-player-head-to-head": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-head-to-head", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Native WTA player ID of the opponent", "in": "path", "name": "opponent_id", "required": true, "type": "integer", "x-example": 326408}, {"default": "asc", "description": "Meeting order", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Surface filter", "enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"description": "true counts only meetings in finals", "in": "query", "name": "finals_only", "type": "boolean"}], "path": "/wta/players/{id}/head-to-head/{opponent_id}", "pathParams": ["id", "opponent_id"], "produces": ["application/json"], "queryParams": [{"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"in": "query", "name": "finals_only", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "wta-player-matches": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-matches", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"default": 0, "description": "Zero-based native page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 10, "description": "Native page size", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}, {"default": "asc", "description": "Date order", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Singles or doubles", "enum": ["S", "D"], "in": "query", "name": "type", "type": "string"}, {"description": "Four-digit season filter", "in": "query", "name": "year", "type": "integer", "x-example": 2025}, {"description": "Tournament group ID from tournament-groups or the calendar", "in": "query", "name": "tournament_group_id", "type": "integer", "x-example": 808}, {"description": "Surface filter", "enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"description": "true returns finals only", "in": "query", "name": "finals_only", "type": "boolean"}], "path": "/wta/players/{id}/matches", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["S", "D"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "tournament_group_id", "type": "integer"}, {"enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"in": "query", "name": "finals_only", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "wta-player-performance": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-performance", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}], "path": "/wta/players/{id}/performance", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-player-ranking-history": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-ranking-history", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Inclusive YYYY-MM-DD start", "in": "query", "name": "from", "type": "string", "x-example": "2025-01-01"}, {"description": "Inclusive YYYY-MM-DD end", "in": "query", "name": "to", "type": "string", "x-example": "2025-12-31"}, {"collectionFormat": "csv", "description": "Unique comma-separated native aggregations; omitted fills all three", "in": "query", "items": {"enum": ["weekly", "yearly", "yearlyTopRank"], "type": "string"}, "name": "aggregation", "type": "array"}], "path": "/wta/players/{id}/ranking-history", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"collectionFormat": "csv", "enum": ["weekly", "yearly", "yearlyTopRank"], "in": "query", "name": "aggregation", "type": "array"}], "security": ["ApiKeyAuth"]}, "wta-player-records": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-records", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Singles or doubles; omitted combines both", "enum": ["S", "D"], "in": "query", "name": "type", "type": "string"}, {"description": "Surface filter", "enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"description": "Native tournament level", "enum": ["Grand Slam", "WTA 1000", "WTA 500", "WTA 250", "WTA 125", "Finals", "Other"], "in": "query", "name": "level", "type": "string"}], "path": "/wta/players/{id}/records", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["S", "D"], "in": "query", "name": "type", "type": "string"}, {"enum": ["hard", "clay", "grass", "carpet"], "in": "query", "name": "surface", "type": "string"}, {"enum": ["Grand Slam", "WTA 1000", "WTA 500", "WTA 250", "WTA 125", "Finals", "Other"], "in": "query", "name": "level", "type": "string"}], "security": ["ApiKeyAuth"]}, "wta-player-search": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-search", "method": "GET", "params": [{"description": "Player name text, e.g. Sabalenka; sent to the source as name", "in": "query", "name": "q", "type": "string", "x-example": "Sabalenka"}, {"description": "WTA country code from /wta/countries; ALL omits the filter", "in": "query", "name": "nationality", "type": "string", "x-example": "BLR"}, {"default": "asc", "description": "Last-name order", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"default": 0, "description": "Zero-based native page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 10, "description": "Native page size", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}], "path": "/wta/players/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "nationality", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "wta-player-tournament-groups": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-tournament-groups", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Four-digit season filter", "in": "query", "name": "year", "type": "integer", "x-example": 2025}], "path": "/wta/players/{id}/tournament-groups", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "wta-player-year": {"bodyParam": null, "bodyRequired": false, "id": "wta-player-year", "method": "GET", "params": [{"description": "Native WTA player ID", "in": "path", "name": "id", "required": true, "type": "integer", "x-example": 320760}, {"description": "Four-digit season", "in": "path", "name": "year", "required": true, "type": "integer", "x-example": 2025}, {"description": "Surface filter", "enum": ["hard", "clay", "grass"], "in": "query", "name": "surface", "type": "string"}, {"description": "true restricts the statistics to finals", "in": "query", "name": "finals_only", "type": "boolean"}], "path": "/wta/players/{id}/year/{year}", "pathParams": ["id", "year"], "produces": ["application/json"], "queryParams": [{"enum": ["hard", "clay", "grass"], "in": "query", "name": "surface", "type": "string"}, {"in": "query", "name": "finals_only", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "wta-rankings": {"bodyParam": null, "bodyRequired": false, "id": "wta-rankings", "method": "GET", "params": [{"description": "Native ranking view", "enum": ["singles", "doubles", "race-singles", "race-doubles"], "in": "path", "name": "view", "required": true, "type": "string", "x-example": "singles"}, {"description": "WTA code from country discovery; player views only; ALL omits nationality", "in": "query", "name": "country", "type": "string"}, {"description": "Requested date YYYY-MM-DD; player views only; omission uses latest publication", "in": "query", "name": "at", "type": "string"}, {"description": "Native sort key; supported values depend on view", "enum": ["rankSingles", "rankDoubles", "RankChampSingles", "LastName", "BirthDate", "TournCountSingles", "TournCountDoubles", "TournCountChamps", "PointsSingles", "PointsDoubles", "PointsChamps", "rank", "points"], "in": "query", "name": "type", "type": "string"}, {"description": "Sort direction; defaults to asc for players or desc for teams", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"default": 0, "description": "Zero-based native page; page * page_size must stay below 5000", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 50, "description": "API page size, 1 to 50", "in": "query", "name": "page_size", "type": "integer"}], "path": "/wta/rankings/{view}", "pathParams": ["view"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "at", "type": "string"}, {"enum": ["rankSingles", "rankDoubles", "RankChampSingles", "LastName", "BirthDate", "TournCountSingles", "TournCountDoubles", "TournCountChamps", "PointsSingles", "PointsDoubles", "PointsChamps", "rank", "points"], "in": "query", "name": "type", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "wta-season-stats": {"bodyParam": null, "bodyRequired": false, "id": "wta-season-stats", "method": "GET", "params": [{"description": "Native statistics year from season-stats/options", "in": "path", "name": "year", "required": true, "type": "integer"}, {"description": "Native statistic used to order the full table", "enum": ["Current_Rank", "MatchCount", "Aces", "Double_Faults", "first_serve_percent", "first_serve_won_percent", "second_serve_won_percent", "service_points_won_percent", "breakpoint_saved_percent", "service_games_won_percent", "first_return_percent", "second_return_percent", "return_games_won_percent", "breakpoint_converted_percent", "return_points_won_percent"], "in": "path", "name": "metric", "required": true, "type": "string"}, {"default": 0, "description": "Native zero-based page", "in": "query", "minimum": 0, "name": "page", "type": "integer"}, {"default": 20, "description": "Native pageSize; bounded to 1..100", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}, {"default": "asc", "description": "Native direction", "enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}], "path": "/wta/season-stats/{year}/{metric}", "pathParams": ["year", "metric"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "wta-season-stats-options": {"bodyParam": null, "bodyRequired": false, "id": "wta-season-stats-options", "method": "GET", "params": [], "path": "/wta/season-stats/options", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}], "path": "/wta/tournaments/{group_id}/{year}", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-draws": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-draws", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}], "path": "/wta/tournaments/{group_id}/{year}/draws", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-matches": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-matches", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}, {"description": "Unique comma-separated native query states U,L,C; omit for the source default", "in": "query", "name": "states", "type": "string"}], "path": "/wta/tournaments/{group_id}/{year}/matches", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "states", "type": "string"}], "security": ["ApiKeyAuth"]}, "wta-tournament-order-of-play": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-order-of-play", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}], "path": "/wta/tournaments/{group_id}/{year}/order-of-play", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-players": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-players", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer"}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer"}], "path": "/wta/tournaments/{group_id}/{year}/players", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-seasons": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-seasons", "method": "GET", "params": [], "path": "/wta/tournament-seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-standings": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-standings", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer", "x-example": 808}, {"description": "Native season from tournament season discovery", "in": "path", "name": "year", "required": true, "type": "integer", "x-example": 2026}], "path": "/wta/tournaments/{group_id}/{year}/standings", "pathParams": ["group_id", "year"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "wta-tournament-winners": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournament-winners", "method": "GET", "params": [{"description": "Native tournament group ID from the calendar", "in": "path", "name": "group_id", "required": true, "type": "integer", "x-example": 808}, {"description": "Four-digit season filter", "in": "query", "name": "year", "type": "integer", "x-example": 2025}], "path": "/wta/tournaments/{group_id}/winners", "pathParams": ["group_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "wta-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "wta-tournaments", "method": "GET", "params": [{"description": "Season from discovery; mutually exclusive with from/to", "in": "query", "name": "season", "type": "integer"}, {"description": "Inclusive YYYY-MM-DD start, required with to when season omitted", "in": "query", "name": "from", "type": "string"}, {"description": "Inclusive YYYY-MM-DD end, required with from when season omitted", "in": "query", "name": "to", "type": "string"}, {"default": 100, "description": "Positive native page size, default100; source caps at100", "in": "query", "name": "page_size", "type": "integer"}, {"collectionFormat": "csv", "description": "Native season-specific levels, comma-separated OR", "in": "query", "items": {"enum": ["WTA 500", "WTA 250", "Grand Slam", "WTA 1000", "Finals", "International", "Premier", "Premier 5", "Premier Mandatory", "ITF", "WTA 125"], "type": "string"}, "name": "level", "type": "array"}, {"collectionFormat": "csv", "description": "Native court surfaces, comma-separated OR", "in": "query", "items": {"enum": ["Hard", "Clay", "Grass", "Carpet"], "type": "string"}, "name": "surface", "type": "array"}, {"default": 0, "description": "Zero-based native page", "in": "query", "name": "page", "type": "integer"}], "path": "/wta/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "page_size", "type": "integer"}, {"collectionFormat": "csv", "enum": ["WTA 500", "WTA 250", "Grand Slam", "WTA 1000", "Finals", "International", "Premier", "Premier 5", "Premier Mandatory", "ITF", "WTA 125"], "in": "query", "name": "level", "type": "array"}, {"collectionFormat": "csv", "enum": ["Hard", "Clay", "Grass", "Carpet"], "in": "query", "name": "surface", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["wta-coach", "wta-coaches", "wta-countries", "wta-match-point-by-point", "wta-match-states", "wta-match-stats", "wta-player", "wta-player-detailed", "wta-player-head-to-head", "wta-player-matches", "wta-player-performance", "wta-player-ranking-history", "wta-player-records", "wta-player-search", "wta-player-tournament-groups", "wta-player-year", "wta-rankings", "wta-season-stats", "wta-season-stats-options", "wta-tournament", "wta-tournament-draws", "wta-tournament-matches", "wta-tournament-order-of-play", "wta-tournament-players", "wta-tournament-seasons", "wta-tournament-standings", "wta-tournament-winners", "wta-tournaments"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-wta-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('coaches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-coaches', params, response_type: response_type)
      end
      define_method('coach') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-coach', params, response_type: response_type)
      end
      define_method('countries') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-countries', params, response_type: response_type)
      end
      define_method('match_states') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-match-states', params, response_type: response_type)
      end
      define_method('player_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-search', params, response_type: response_type)
      end
      define_method('player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player', params, response_type: response_type)
      end
      define_method('player_detailed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-detailed', params, response_type: response_type)
      end
      define_method('player_head_to_head') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-head-to-head', params, response_type: response_type)
      end
      define_method('player_matches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-matches', params, response_type: response_type)
      end
      define_method('player_performance') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-performance', params, response_type: response_type)
      end
      define_method('player_ranking_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-ranking-history', params, response_type: response_type)
      end
      define_method('player_records') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-records', params, response_type: response_type)
      end
      define_method('player_tournament_groups') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-tournament-groups', params, response_type: response_type)
      end
      define_method('player_year') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-player-year', params, response_type: response_type)
      end
      define_method('rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-rankings', params, response_type: response_type)
      end
      define_method('season_stats_options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-season-stats-options', params, response_type: response_type)
      end
      define_method('season_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-season-stats', params, response_type: response_type)
      end
      define_method('tournament_seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournament-seasons', params, response_type: response_type)
      end
      define_method('tournaments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournaments', params, response_type: response_type)
      end
      define_method('tournament_winners') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournament-winners', params, response_type: response_type)
      end
      define_method('tournament') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournament', params, response_type: response_type)
      end
      define_method('tournament_draws') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournament-draws', params, response_type: response_type)
      end
      define_method('tournament_matches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournament-matches', params, response_type: response_type)
      end
      define_method('match_point_by_point') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-match-point-by-point', params, response_type: response_type)
      end
      define_method('match_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-match-stats', params, response_type: response_type)
      end
      define_method('tournament_order_of_play') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournament-order-of-play', params, response_type: response_type)
      end
      define_method('tournament_players') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournament-players', params, response_type: response_type)
      end
      define_method('tournament_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('wta-tournament-standings', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
