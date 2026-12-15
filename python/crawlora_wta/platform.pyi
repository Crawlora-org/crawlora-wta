from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelWtaPlayerObjectResponseDoc = TypedDict('ModelWtaPlayerObjectResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelWtaTournamentResourceResponseDoc = TypedDict('ModelWtaTournamentResourceResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelWtaPlayerListResponseDoc = TypedDict('ModelWtaPlayerListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[dict[str, Any]]],
    'msg': NotRequired[str],
}, total=False)

ModelWtaTournamentsResponseDoc = TypedDict('ModelWtaTournamentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWtaCalendarPage],
    'msg': NotRequired[str],
}, total=False)

ModelWtaCalendarPage = TypedDict('ModelWtaCalendarPage', {
    'content': NotRequired[list[ModelWtaTournament]],
    'pageInfo': NotRequired[ModelWtaCalendarPageInfo],
}, total=False)

ModelWtaCalendarPageInfo = TypedDict('ModelWtaCalendarPageInfo', {
    'numEntries': NotRequired[int],
    'numPages': NotRequired[int],
    'page': NotRequired[int],
    'pageSize': NotRequired[int],
}, total=False)

ModelWtaTournament = TypedDict('ModelWtaTournament', {
    'city': NotRequired[str],
    'country': NotRequired[str],
    'doublesDrawSize': NotRequired[int],
    'endDate': NotRequired[str],
    'inOutdoor': NotRequired[str],
    'level': NotRequired[str],
    'prizeMoney': NotRequired[float],
    'prizeMoneyCurrency': NotRequired[str],
    'singlesDrawSize': NotRequired[int],
    'startDate': NotRequired[str],
    'status': NotRequired[str],
    'surface': NotRequired[str],
    'title': NotRequired[str],
    'tournamentGroup': NotRequired[ModelWtaTournamentGroup],
    'year': NotRequired[int],
}, total=False)

ModelWtaTournamentGroup = TypedDict('ModelWtaTournamentGroup', {
    'id': NotRequired[int],
    'level': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelWtaTournamentSeasonsResponseDoc = TypedDict('ModelWtaTournamentSeasonsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[int]],
    'msg': NotRequired[str],
}, total=False)

ModelWtaSeasonStatsResponseDoc = TypedDict('ModelWtaSeasonStatsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[dict[str, Any]]],
    'msg': NotRequired[str],
}, total=False)

ModelWtaSeasonStatsOptionsResponseDoc = TypedDict('ModelWtaSeasonStatsOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWtaSeasonStatsOptions],
    'msg': NotRequired[str],
}, total=False)

ModelWtaSeasonStatsOptions = TypedDict('ModelWtaSeasonStatsOptions', {
    'current_year': NotRequired[int],
    'directions': NotRequired[list[str]],
    'metrics': NotRequired[list[str]],
    'years': NotRequired[list[int]],
}, total=False)

ModelWtaRankingsResponseDoc = TypedDict('ModelWtaRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelWtaRanking]],
    'msg': NotRequired[str],
}, total=False)

ModelWtaRanking = TypedDict('ModelWtaRanking', {
    'movement': NotRequired[float],
    'player': NotRequired[ModelWtaPlayer],
    'player1': NotRequired[ModelWtaPlayer],
    'player2': NotRequired[ModelWtaPlayer],
    'points': NotRequired[float],
    'rankedAt': NotRequired[str],
    'ranking': NotRequired[float],
    'tournamentsPlayed': NotRequired[float],
}, total=False)

ModelWtaPlayer = TypedDict('ModelWtaPlayer', {
    'countryCode': NotRequired[str],
    'firstName': NotRequired[str],
    'fullName': NotRequired[str],
    'id': NotRequired[int],
    'lastName': NotRequired[str],
}, total=False)

ModelWtaMatchStatesResponseDoc = TypedDict('ModelWtaMatchStatesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelWtaMatchStateChoice]],
    'msg': NotRequired[str],
}, total=False)

ModelWtaMatchStateChoice = TypedDict('ModelWtaMatchStateChoice', {
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelWtaCountriesResponseDoc = TypedDict('ModelWtaCountriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelWtaCountry]],
    'msg': NotRequired[str],
}, total=False)

ModelWtaCountry = TypedDict('ModelWtaCountry', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

WtaCoachesResponse = ModelWtaPlayerObjectResponseDoc
WtaCoachesParams = TypedDict('WtaCoachesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
}, total=False)

WtaCoachResponse = ModelWtaPlayerObjectResponseDoc
WtaCoachParams = TypedDict('WtaCoachParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

WtaCountriesResponse = ModelWtaCountriesResponseDoc
WtaCountriesParams = TypedDict('WtaCountriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

WtaMatchStatesResponse = ModelWtaMatchStatesResponseDoc
WtaMatchStatesParams = TypedDict('WtaMatchStatesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

WtaPlayerSearchResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerSearchParams = TypedDict('WtaPlayerSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'nationality': NotRequired[str],
    'sort': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

WtaPlayerResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerParams = TypedDict('WtaPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

WtaPlayerDetailedResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerDetailedParams = TypedDict('WtaPlayerDetailedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

WtaPlayerHeadToHeadResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerHeadToHeadParams = TypedDict('WtaPlayerHeadToHeadParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'opponent_id': Required[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerMatchesResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerMatchesParams = TypedDict('WtaPlayerMatchesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'type': NotRequired[Literal['S', 'D']],
    'year': NotRequired[int],
    'tournament_group_id': NotRequired[int],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerPerformanceResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerPerformanceParams = TypedDict('WtaPlayerPerformanceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

WtaPlayerRankingHistoryResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerRankingHistoryParams = TypedDict('WtaPlayerRankingHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'aggregation': NotRequired[list[Literal['weekly', 'yearly', 'yearlyTopRank']]],
}, total=False)

WtaPlayerRecordsResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerRecordsParams = TypedDict('WtaPlayerRecordsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'type': NotRequired[Literal['S', 'D']],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'level': NotRequired[Literal['Grand Slam', 'WTA 1000', 'WTA 500', 'WTA 250', 'WTA 125', 'Finals', 'Other']],
}, total=False)

WtaPlayerTournamentGroupsResponse = ModelWtaPlayerListResponseDoc
WtaPlayerTournamentGroupsParams = TypedDict('WtaPlayerTournamentGroupsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'year': NotRequired[int],
}, total=False)

WtaPlayerYearResponse = ModelWtaPlayerObjectResponseDoc
WtaPlayerYearParams = TypedDict('WtaPlayerYearParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'year': Required[int],
    'surface': NotRequired[Literal['hard', 'clay', 'grass']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaRankingsResponse = ModelWtaRankingsResponseDoc
WtaRankingsParams = TypedDict('WtaRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'view': Required[Literal['singles', 'doubles', 'race-singles', 'race-doubles']],
    'country': NotRequired[str],
    'at': NotRequired[str],
    'type': NotRequired[Literal['rankSingles', 'rankDoubles', 'RankChampSingles', 'LastName', 'BirthDate', 'TournCountSingles', 'TournCountDoubles', 'TournCountChamps', 'PointsSingles', 'PointsDoubles', 'PointsChamps', 'rank', 'points']],
    'sort': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

WtaSeasonStatsOptionsResponse = ModelWtaSeasonStatsOptionsResponseDoc
WtaSeasonStatsOptionsParams = TypedDict('WtaSeasonStatsOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

WtaSeasonStatsResponse = ModelWtaSeasonStatsResponseDoc
WtaSeasonStatsParams = TypedDict('WtaSeasonStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[int],
    'metric': Required[Literal['Current_Rank', 'MatchCount', 'Aces', 'Double_Faults', 'first_serve_percent', 'first_serve_won_percent', 'second_serve_won_percent', 'service_points_won_percent', 'breakpoint_saved_percent', 'service_games_won_percent', 'first_return_percent', 'second_return_percent', 'return_games_won_percent', 'breakpoint_converted_percent', 'return_points_won_percent']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
}, total=False)

WtaTournamentSeasonsResponse = ModelWtaTournamentSeasonsResponseDoc
WtaTournamentSeasonsParams = TypedDict('WtaTournamentSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

WtaTournamentsResponse = ModelWtaTournamentsResponseDoc
WtaTournamentsParams = TypedDict('WtaTournamentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page_size': NotRequired[int],
    'level': NotRequired[list[Literal['WTA 500', 'WTA 250', 'Grand Slam', 'WTA 1000', 'Finals', 'International', 'Premier', 'Premier 5', 'Premier Mandatory', 'ITF', 'WTA 125']]],
    'surface': NotRequired[list[Literal['Hard', 'Clay', 'Grass', 'Carpet']]],
    'page': NotRequired[int],
}, total=False)

WtaTournamentWinnersResponse = ModelWtaPlayerListResponseDoc
WtaTournamentWinnersParams = TypedDict('WtaTournamentWinnersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': NotRequired[int],
}, total=False)

WtaTournamentResponse = ModelWtaTournamentResourceResponseDoc
WtaTournamentParams = TypedDict('WtaTournamentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentDrawsResponse = ModelWtaTournamentResourceResponseDoc
WtaTournamentDrawsParams = TypedDict('WtaTournamentDrawsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentMatchesResponse = ModelWtaTournamentResourceResponseDoc
WtaTournamentMatchesParams = TypedDict('WtaTournamentMatchesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': Required[int],
    'states': NotRequired[str],
}, total=False)

WtaMatchPointByPointResponse = ModelWtaTournamentResourceResponseDoc
WtaMatchPointByPointParams = TypedDict('WtaMatchPointByPointParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': Required[int],
    'match_id': Required[str],
}, total=False)

WtaMatchStatsResponse = ModelWtaTournamentResourceResponseDoc
WtaMatchStatsParams = TypedDict('WtaMatchStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': Required[int],
    'match_id': Required[str],
}, total=False)

WtaTournamentOrderOfPlayResponse = ModelWtaTournamentResourceResponseDoc
WtaTournamentOrderOfPlayParams = TypedDict('WtaTournamentOrderOfPlayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentPlayersResponse = ModelWtaTournamentResourceResponseDoc
WtaTournamentPlayersParams = TypedDict('WtaTournamentPlayersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentStandingsResponse = ModelWtaPlayerObjectResponseDoc
WtaTournamentStandingsParams = TypedDict('WtaTournamentStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

class WtaGroup:
    @overload
    def coaches(self, **params: Unpack[WtaCoachesStreamParams]) -> BinaryIO: ...
    @overload
    def coaches(self, **params: Unpack[WtaCoachesTextResponseParams]) -> str: ...
    @overload
    def coaches(self, **params: Unpack[WtaCoachesDefaultParams]) -> WtaCoachesResponse: ...
    @overload
    def coach(self, **params: Unpack[WtaCoachStreamParams]) -> BinaryIO: ...
    @overload
    def coach(self, **params: Unpack[WtaCoachTextResponseParams]) -> str: ...
    @overload
    def coach(self, **params: Unpack[WtaCoachDefaultParams]) -> WtaCoachResponse: ...
    @overload
    def countries(self, **params: Unpack[WtaCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def countries(self, **params: Unpack[WtaCountriesTextResponseParams]) -> str: ...
    @overload
    def countries(self, **params: Unpack[WtaCountriesDefaultParams]) -> WtaCountriesResponse: ...
    @overload
    def match_states(self, **params: Unpack[WtaMatchStatesStreamParams]) -> BinaryIO: ...
    @overload
    def match_states(self, **params: Unpack[WtaMatchStatesTextResponseParams]) -> str: ...
    @overload
    def match_states(self, **params: Unpack[WtaMatchStatesDefaultParams]) -> WtaMatchStatesResponse: ...
    @overload
    def player_search(self, **params: Unpack[WtaPlayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    def player_search(self, **params: Unpack[WtaPlayerSearchTextResponseParams]) -> str: ...
    @overload
    def player_search(self, **params: Unpack[WtaPlayerSearchDefaultParams]) -> WtaPlayerSearchResponse: ...
    @overload
    def player(self, **params: Unpack[WtaPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[WtaPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[WtaPlayerDefaultParams]) -> WtaPlayerResponse: ...
    @overload
    def player_detailed(self, **params: Unpack[WtaPlayerDetailedStreamParams]) -> BinaryIO: ...
    @overload
    def player_detailed(self, **params: Unpack[WtaPlayerDetailedTextResponseParams]) -> str: ...
    @overload
    def player_detailed(self, **params: Unpack[WtaPlayerDetailedDefaultParams]) -> WtaPlayerDetailedResponse: ...
    @overload
    def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadStreamParams]) -> BinaryIO: ...
    @overload
    def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadTextResponseParams]) -> str: ...
    @overload
    def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadDefaultParams]) -> WtaPlayerHeadToHeadResponse: ...
    @overload
    def player_matches(self, **params: Unpack[WtaPlayerMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def player_matches(self, **params: Unpack[WtaPlayerMatchesTextResponseParams]) -> str: ...
    @overload
    def player_matches(self, **params: Unpack[WtaPlayerMatchesDefaultParams]) -> WtaPlayerMatchesResponse: ...
    @overload
    def player_performance(self, **params: Unpack[WtaPlayerPerformanceStreamParams]) -> BinaryIO: ...
    @overload
    def player_performance(self, **params: Unpack[WtaPlayerPerformanceTextResponseParams]) -> str: ...
    @overload
    def player_performance(self, **params: Unpack[WtaPlayerPerformanceDefaultParams]) -> WtaPlayerPerformanceResponse: ...
    @overload
    def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryTextResponseParams]) -> str: ...
    @overload
    def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryDefaultParams]) -> WtaPlayerRankingHistoryResponse: ...
    @overload
    def player_records(self, **params: Unpack[WtaPlayerRecordsStreamParams]) -> BinaryIO: ...
    @overload
    def player_records(self, **params: Unpack[WtaPlayerRecordsTextResponseParams]) -> str: ...
    @overload
    def player_records(self, **params: Unpack[WtaPlayerRecordsDefaultParams]) -> WtaPlayerRecordsResponse: ...
    @overload
    def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsStreamParams]) -> BinaryIO: ...
    @overload
    def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsTextResponseParams]) -> str: ...
    @overload
    def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsDefaultParams]) -> WtaPlayerTournamentGroupsResponse: ...
    @overload
    def player_year(self, **params: Unpack[WtaPlayerYearStreamParams]) -> BinaryIO: ...
    @overload
    def player_year(self, **params: Unpack[WtaPlayerYearTextResponseParams]) -> str: ...
    @overload
    def player_year(self, **params: Unpack[WtaPlayerYearDefaultParams]) -> WtaPlayerYearResponse: ...
    @overload
    def rankings(self, **params: Unpack[WtaRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[WtaRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[WtaRankingsDefaultParams]) -> WtaRankingsResponse: ...
    @overload
    def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsTextResponseParams]) -> str: ...
    @overload
    def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsDefaultParams]) -> WtaSeasonStatsOptionsResponse: ...
    @overload
    def season_stats(self, **params: Unpack[WtaSeasonStatsStreamParams]) -> BinaryIO: ...
    @overload
    def season_stats(self, **params: Unpack[WtaSeasonStatsTextResponseParams]) -> str: ...
    @overload
    def season_stats(self, **params: Unpack[WtaSeasonStatsDefaultParams]) -> WtaSeasonStatsResponse: ...
    @overload
    def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsTextResponseParams]) -> str: ...
    @overload
    def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsDefaultParams]) -> WtaTournamentSeasonsResponse: ...
    @overload
    def tournaments(self, **params: Unpack[WtaTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments(self, **params: Unpack[WtaTournamentsTextResponseParams]) -> str: ...
    @overload
    def tournaments(self, **params: Unpack[WtaTournamentsDefaultParams]) -> WtaTournamentsResponse: ...
    @overload
    def tournament_winners(self, **params: Unpack[WtaTournamentWinnersStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_winners(self, **params: Unpack[WtaTournamentWinnersTextResponseParams]) -> str: ...
    @overload
    def tournament_winners(self, **params: Unpack[WtaTournamentWinnersDefaultParams]) -> WtaTournamentWinnersResponse: ...
    @overload
    def tournament(self, **params: Unpack[WtaTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def tournament(self, **params: Unpack[WtaTournamentTextResponseParams]) -> str: ...
    @overload
    def tournament(self, **params: Unpack[WtaTournamentDefaultParams]) -> WtaTournamentResponse: ...
    @overload
    def tournament_draws(self, **params: Unpack[WtaTournamentDrawsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_draws(self, **params: Unpack[WtaTournamentDrawsTextResponseParams]) -> str: ...
    @overload
    def tournament_draws(self, **params: Unpack[WtaTournamentDrawsDefaultParams]) -> WtaTournamentDrawsResponse: ...
    @overload
    def tournament_matches(self, **params: Unpack[WtaTournamentMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_matches(self, **params: Unpack[WtaTournamentMatchesTextResponseParams]) -> str: ...
    @overload
    def tournament_matches(self, **params: Unpack[WtaTournamentMatchesDefaultParams]) -> WtaTournamentMatchesResponse: ...
    @overload
    def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointStreamParams]) -> BinaryIO: ...
    @overload
    def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointTextResponseParams]) -> str: ...
    @overload
    def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointDefaultParams]) -> WtaMatchPointByPointResponse: ...
    @overload
    def match_stats(self, **params: Unpack[WtaMatchStatsStreamParams]) -> BinaryIO: ...
    @overload
    def match_stats(self, **params: Unpack[WtaMatchStatsTextResponseParams]) -> str: ...
    @overload
    def match_stats(self, **params: Unpack[WtaMatchStatsDefaultParams]) -> WtaMatchStatsResponse: ...
    @overload
    def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayTextResponseParams]) -> str: ...
    @overload
    def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayDefaultParams]) -> WtaTournamentOrderOfPlayResponse: ...
    @overload
    def tournament_players(self, **params: Unpack[WtaTournamentPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_players(self, **params: Unpack[WtaTournamentPlayersTextResponseParams]) -> str: ...
    @overload
    def tournament_players(self, **params: Unpack[WtaTournamentPlayersDefaultParams]) -> WtaTournamentPlayersResponse: ...
    @overload
    def tournament_standings(self, **params: Unpack[WtaTournamentStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_standings(self, **params: Unpack[WtaTournamentStandingsTextResponseParams]) -> str: ...
    @overload
    def tournament_standings(self, **params: Unpack[WtaTournamentStandingsDefaultParams]) -> WtaTournamentStandingsResponse: ...

OperationId = Literal[
    'wta-coaches',
    'wta-coach',
    'wta-countries',
    'wta-match-states',
    'wta-player-search',
    'wta-player',
    'wta-player-detailed',
    'wta-player-head-to-head',
    'wta-player-matches',
    'wta-player-performance',
    'wta-player-ranking-history',
    'wta-player-records',
    'wta-player-tournament-groups',
    'wta-player-year',
    'wta-rankings',
    'wta-season-stats-options',
    'wta-season-stats',
    'wta-tournament-seasons',
    'wta-tournaments',
    'wta-tournament-winners',
    'wta-tournament',
    'wta-tournament-draws',
    'wta-tournament-matches',
    'wta-match-point-by-point',
    'wta-match-stats',
    'wta-tournament-order-of-play',
    'wta-tournament-players',
    'wta-tournament-standings',
]

class CrawloraClient:
    wta: WtaGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-coaches'],
        params: WtaCoachesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaCoachesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-coach'],
        params: WtaCoachParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaCoachResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-countries'],
        params: WtaCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaCountriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-match-states'],
        params: WtaMatchStatesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaMatchStatesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-search'],
        params: WtaPlayerSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player'],
        params: WtaPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-detailed'],
        params: WtaPlayerDetailedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerDetailedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-head-to-head'],
        params: WtaPlayerHeadToHeadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerHeadToHeadResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-matches'],
        params: WtaPlayerMatchesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerMatchesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-performance'],
        params: WtaPlayerPerformanceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerPerformanceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-ranking-history'],
        params: WtaPlayerRankingHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerRankingHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-records'],
        params: WtaPlayerRecordsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerRecordsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-tournament-groups'],
        params: WtaPlayerTournamentGroupsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerTournamentGroupsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-player-year'],
        params: WtaPlayerYearParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerYearResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-rankings'],
        params: WtaRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-season-stats-options'],
        params: WtaSeasonStatsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaSeasonStatsOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-season-stats'],
        params: WtaSeasonStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaSeasonStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournament-seasons'],
        params: WtaTournamentSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournaments'],
        params: WtaTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournament-winners'],
        params: WtaTournamentWinnersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentWinnersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournament'],
        params: WtaTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournament-draws'],
        params: WtaTournamentDrawsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentDrawsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournament-matches'],
        params: WtaTournamentMatchesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentMatchesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-match-point-by-point'],
        params: WtaMatchPointByPointParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaMatchPointByPointResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-match-stats'],
        params: WtaMatchStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaMatchStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournament-order-of-play'],
        params: WtaTournamentOrderOfPlayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentOrderOfPlayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournament-players'],
        params: WtaTournamentPlayersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentPlayersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['wta-tournament-standings'],
        params: WtaTournamentStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-coaches'],
        params: WtaCoachesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaCoachesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-coach'],
        params: WtaCoachParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaCoachResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-countries'],
        params: WtaCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaCountriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-match-states'],
        params: WtaMatchStatesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaMatchStatesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-search'],
        params: WtaPlayerSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player'],
        params: WtaPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-detailed'],
        params: WtaPlayerDetailedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerDetailedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-head-to-head'],
        params: WtaPlayerHeadToHeadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerHeadToHeadResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-matches'],
        params: WtaPlayerMatchesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerMatchesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-performance'],
        params: WtaPlayerPerformanceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerPerformanceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-ranking-history'],
        params: WtaPlayerRankingHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerRankingHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-records'],
        params: WtaPlayerRecordsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerRecordsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-tournament-groups'],
        params: WtaPlayerTournamentGroupsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerTournamentGroupsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-player-year'],
        params: WtaPlayerYearParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaPlayerYearResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-rankings'],
        params: WtaRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-season-stats-options'],
        params: WtaSeasonStatsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaSeasonStatsOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-season-stats'],
        params: WtaSeasonStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaSeasonStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournament-seasons'],
        params: WtaTournamentSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournaments'],
        params: WtaTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournament-winners'],
        params: WtaTournamentWinnersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentWinnersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournament'],
        params: WtaTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournament-draws'],
        params: WtaTournamentDrawsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentDrawsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournament-matches'],
        params: WtaTournamentMatchesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentMatchesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-match-point-by-point'],
        params: WtaMatchPointByPointParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaMatchPointByPointResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-match-stats'],
        params: WtaMatchStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaMatchStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournament-order-of-play'],
        params: WtaTournamentOrderOfPlayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentOrderOfPlayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournament-players'],
        params: WtaTournamentPlayersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentPlayersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['wta-tournament-standings'],
        params: WtaTournamentStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WtaTournamentStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class WTAClient(CrawloraClient):
    def __enter__(self) -> WTAClient: ...
    @overload
    def coaches(self, **params: Unpack[WtaCoachesStreamParams]) -> BinaryIO: ...
    @overload
    def coaches(self, **params: Unpack[WtaCoachesTextResponseParams]) -> str: ...
    @overload
    def coaches(self, **params: Unpack[WtaCoachesDefaultParams]) -> WtaCoachesResponse: ...
    @overload
    def coach(self, **params: Unpack[WtaCoachStreamParams]) -> BinaryIO: ...
    @overload
    def coach(self, **params: Unpack[WtaCoachTextResponseParams]) -> str: ...
    @overload
    def coach(self, **params: Unpack[WtaCoachDefaultParams]) -> WtaCoachResponse: ...
    @overload
    def countries(self, **params: Unpack[WtaCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def countries(self, **params: Unpack[WtaCountriesTextResponseParams]) -> str: ...
    @overload
    def countries(self, **params: Unpack[WtaCountriesDefaultParams]) -> WtaCountriesResponse: ...
    @overload
    def match_states(self, **params: Unpack[WtaMatchStatesStreamParams]) -> BinaryIO: ...
    @overload
    def match_states(self, **params: Unpack[WtaMatchStatesTextResponseParams]) -> str: ...
    @overload
    def match_states(self, **params: Unpack[WtaMatchStatesDefaultParams]) -> WtaMatchStatesResponse: ...
    @overload
    def player_search(self, **params: Unpack[WtaPlayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    def player_search(self, **params: Unpack[WtaPlayerSearchTextResponseParams]) -> str: ...
    @overload
    def player_search(self, **params: Unpack[WtaPlayerSearchDefaultParams]) -> WtaPlayerSearchResponse: ...
    @overload
    def player(self, **params: Unpack[WtaPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[WtaPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[WtaPlayerDefaultParams]) -> WtaPlayerResponse: ...
    @overload
    def player_detailed(self, **params: Unpack[WtaPlayerDetailedStreamParams]) -> BinaryIO: ...
    @overload
    def player_detailed(self, **params: Unpack[WtaPlayerDetailedTextResponseParams]) -> str: ...
    @overload
    def player_detailed(self, **params: Unpack[WtaPlayerDetailedDefaultParams]) -> WtaPlayerDetailedResponse: ...
    @overload
    def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadStreamParams]) -> BinaryIO: ...
    @overload
    def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadTextResponseParams]) -> str: ...
    @overload
    def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadDefaultParams]) -> WtaPlayerHeadToHeadResponse: ...
    @overload
    def player_matches(self, **params: Unpack[WtaPlayerMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def player_matches(self, **params: Unpack[WtaPlayerMatchesTextResponseParams]) -> str: ...
    @overload
    def player_matches(self, **params: Unpack[WtaPlayerMatchesDefaultParams]) -> WtaPlayerMatchesResponse: ...
    @overload
    def player_performance(self, **params: Unpack[WtaPlayerPerformanceStreamParams]) -> BinaryIO: ...
    @overload
    def player_performance(self, **params: Unpack[WtaPlayerPerformanceTextResponseParams]) -> str: ...
    @overload
    def player_performance(self, **params: Unpack[WtaPlayerPerformanceDefaultParams]) -> WtaPlayerPerformanceResponse: ...
    @overload
    def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryTextResponseParams]) -> str: ...
    @overload
    def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryDefaultParams]) -> WtaPlayerRankingHistoryResponse: ...
    @overload
    def player_records(self, **params: Unpack[WtaPlayerRecordsStreamParams]) -> BinaryIO: ...
    @overload
    def player_records(self, **params: Unpack[WtaPlayerRecordsTextResponseParams]) -> str: ...
    @overload
    def player_records(self, **params: Unpack[WtaPlayerRecordsDefaultParams]) -> WtaPlayerRecordsResponse: ...
    @overload
    def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsStreamParams]) -> BinaryIO: ...
    @overload
    def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsTextResponseParams]) -> str: ...
    @overload
    def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsDefaultParams]) -> WtaPlayerTournamentGroupsResponse: ...
    @overload
    def player_year(self, **params: Unpack[WtaPlayerYearStreamParams]) -> BinaryIO: ...
    @overload
    def player_year(self, **params: Unpack[WtaPlayerYearTextResponseParams]) -> str: ...
    @overload
    def player_year(self, **params: Unpack[WtaPlayerYearDefaultParams]) -> WtaPlayerYearResponse: ...
    @overload
    def rankings(self, **params: Unpack[WtaRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[WtaRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[WtaRankingsDefaultParams]) -> WtaRankingsResponse: ...
    @overload
    def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsTextResponseParams]) -> str: ...
    @overload
    def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsDefaultParams]) -> WtaSeasonStatsOptionsResponse: ...
    @overload
    def season_stats(self, **params: Unpack[WtaSeasonStatsStreamParams]) -> BinaryIO: ...
    @overload
    def season_stats(self, **params: Unpack[WtaSeasonStatsTextResponseParams]) -> str: ...
    @overload
    def season_stats(self, **params: Unpack[WtaSeasonStatsDefaultParams]) -> WtaSeasonStatsResponse: ...
    @overload
    def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsTextResponseParams]) -> str: ...
    @overload
    def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsDefaultParams]) -> WtaTournamentSeasonsResponse: ...
    @overload
    def tournaments(self, **params: Unpack[WtaTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments(self, **params: Unpack[WtaTournamentsTextResponseParams]) -> str: ...
    @overload
    def tournaments(self, **params: Unpack[WtaTournamentsDefaultParams]) -> WtaTournamentsResponse: ...
    @overload
    def tournament_winners(self, **params: Unpack[WtaTournamentWinnersStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_winners(self, **params: Unpack[WtaTournamentWinnersTextResponseParams]) -> str: ...
    @overload
    def tournament_winners(self, **params: Unpack[WtaTournamentWinnersDefaultParams]) -> WtaTournamentWinnersResponse: ...
    @overload
    def tournament(self, **params: Unpack[WtaTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def tournament(self, **params: Unpack[WtaTournamentTextResponseParams]) -> str: ...
    @overload
    def tournament(self, **params: Unpack[WtaTournamentDefaultParams]) -> WtaTournamentResponse: ...
    @overload
    def tournament_draws(self, **params: Unpack[WtaTournamentDrawsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_draws(self, **params: Unpack[WtaTournamentDrawsTextResponseParams]) -> str: ...
    @overload
    def tournament_draws(self, **params: Unpack[WtaTournamentDrawsDefaultParams]) -> WtaTournamentDrawsResponse: ...
    @overload
    def tournament_matches(self, **params: Unpack[WtaTournamentMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_matches(self, **params: Unpack[WtaTournamentMatchesTextResponseParams]) -> str: ...
    @overload
    def tournament_matches(self, **params: Unpack[WtaTournamentMatchesDefaultParams]) -> WtaTournamentMatchesResponse: ...
    @overload
    def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointStreamParams]) -> BinaryIO: ...
    @overload
    def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointTextResponseParams]) -> str: ...
    @overload
    def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointDefaultParams]) -> WtaMatchPointByPointResponse: ...
    @overload
    def match_stats(self, **params: Unpack[WtaMatchStatsStreamParams]) -> BinaryIO: ...
    @overload
    def match_stats(self, **params: Unpack[WtaMatchStatsTextResponseParams]) -> str: ...
    @overload
    def match_stats(self, **params: Unpack[WtaMatchStatsDefaultParams]) -> WtaMatchStatsResponse: ...
    @overload
    def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayTextResponseParams]) -> str: ...
    @overload
    def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayDefaultParams]) -> WtaTournamentOrderOfPlayResponse: ...
    @overload
    def tournament_players(self, **params: Unpack[WtaTournamentPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_players(self, **params: Unpack[WtaTournamentPlayersTextResponseParams]) -> str: ...
    @overload
    def tournament_players(self, **params: Unpack[WtaTournamentPlayersDefaultParams]) -> WtaTournamentPlayersResponse: ...
    @overload
    def tournament_standings(self, **params: Unpack[WtaTournamentStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_standings(self, **params: Unpack[WtaTournamentStandingsTextResponseParams]) -> str: ...
    @overload
    def tournament_standings(self, **params: Unpack[WtaTournamentStandingsDefaultParams]) -> WtaTournamentStandingsResponse: ...

class AsyncWTAClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncWTAClient: ...
    wta: _AsyncWtaGroup
    @overload
    async def coaches(self, **params: Unpack[WtaCoachesStreamParams]) -> BinaryIO: ...
    @overload
    async def coaches(self, **params: Unpack[WtaCoachesTextResponseParams]) -> str: ...
    @overload
    async def coaches(self, **params: Unpack[WtaCoachesDefaultParams]) -> WtaCoachesResponse: ...
    @overload
    async def coach(self, **params: Unpack[WtaCoachStreamParams]) -> BinaryIO: ...
    @overload
    async def coach(self, **params: Unpack[WtaCoachTextResponseParams]) -> str: ...
    @overload
    async def coach(self, **params: Unpack[WtaCoachDefaultParams]) -> WtaCoachResponse: ...
    @overload
    async def countries(self, **params: Unpack[WtaCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def countries(self, **params: Unpack[WtaCountriesTextResponseParams]) -> str: ...
    @overload
    async def countries(self, **params: Unpack[WtaCountriesDefaultParams]) -> WtaCountriesResponse: ...
    @overload
    async def match_states(self, **params: Unpack[WtaMatchStatesStreamParams]) -> BinaryIO: ...
    @overload
    async def match_states(self, **params: Unpack[WtaMatchStatesTextResponseParams]) -> str: ...
    @overload
    async def match_states(self, **params: Unpack[WtaMatchStatesDefaultParams]) -> WtaMatchStatesResponse: ...
    @overload
    async def player_search(self, **params: Unpack[WtaPlayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def player_search(self, **params: Unpack[WtaPlayerSearchTextResponseParams]) -> str: ...
    @overload
    async def player_search(self, **params: Unpack[WtaPlayerSearchDefaultParams]) -> WtaPlayerSearchResponse: ...
    @overload
    async def player(self, **params: Unpack[WtaPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[WtaPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[WtaPlayerDefaultParams]) -> WtaPlayerResponse: ...
    @overload
    async def player_detailed(self, **params: Unpack[WtaPlayerDetailedStreamParams]) -> BinaryIO: ...
    @overload
    async def player_detailed(self, **params: Unpack[WtaPlayerDetailedTextResponseParams]) -> str: ...
    @overload
    async def player_detailed(self, **params: Unpack[WtaPlayerDetailedDefaultParams]) -> WtaPlayerDetailedResponse: ...
    @overload
    async def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadStreamParams]) -> BinaryIO: ...
    @overload
    async def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadTextResponseParams]) -> str: ...
    @overload
    async def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadDefaultParams]) -> WtaPlayerHeadToHeadResponse: ...
    @overload
    async def player_matches(self, **params: Unpack[WtaPlayerMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def player_matches(self, **params: Unpack[WtaPlayerMatchesTextResponseParams]) -> str: ...
    @overload
    async def player_matches(self, **params: Unpack[WtaPlayerMatchesDefaultParams]) -> WtaPlayerMatchesResponse: ...
    @overload
    async def player_performance(self, **params: Unpack[WtaPlayerPerformanceStreamParams]) -> BinaryIO: ...
    @overload
    async def player_performance(self, **params: Unpack[WtaPlayerPerformanceTextResponseParams]) -> str: ...
    @overload
    async def player_performance(self, **params: Unpack[WtaPlayerPerformanceDefaultParams]) -> WtaPlayerPerformanceResponse: ...
    @overload
    async def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryTextResponseParams]) -> str: ...
    @overload
    async def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryDefaultParams]) -> WtaPlayerRankingHistoryResponse: ...
    @overload
    async def player_records(self, **params: Unpack[WtaPlayerRecordsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_records(self, **params: Unpack[WtaPlayerRecordsTextResponseParams]) -> str: ...
    @overload
    async def player_records(self, **params: Unpack[WtaPlayerRecordsDefaultParams]) -> WtaPlayerRecordsResponse: ...
    @overload
    async def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsTextResponseParams]) -> str: ...
    @overload
    async def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsDefaultParams]) -> WtaPlayerTournamentGroupsResponse: ...
    @overload
    async def player_year(self, **params: Unpack[WtaPlayerYearStreamParams]) -> BinaryIO: ...
    @overload
    async def player_year(self, **params: Unpack[WtaPlayerYearTextResponseParams]) -> str: ...
    @overload
    async def player_year(self, **params: Unpack[WtaPlayerYearDefaultParams]) -> WtaPlayerYearResponse: ...
    @overload
    async def rankings(self, **params: Unpack[WtaRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[WtaRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[WtaRankingsDefaultParams]) -> WtaRankingsResponse: ...
    @overload
    async def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsTextResponseParams]) -> str: ...
    @overload
    async def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsDefaultParams]) -> WtaSeasonStatsOptionsResponse: ...
    @overload
    async def season_stats(self, **params: Unpack[WtaSeasonStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_stats(self, **params: Unpack[WtaSeasonStatsTextResponseParams]) -> str: ...
    @overload
    async def season_stats(self, **params: Unpack[WtaSeasonStatsDefaultParams]) -> WtaSeasonStatsResponse: ...
    @overload
    async def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsTextResponseParams]) -> str: ...
    @overload
    async def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsDefaultParams]) -> WtaTournamentSeasonsResponse: ...
    @overload
    async def tournaments(self, **params: Unpack[WtaTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments(self, **params: Unpack[WtaTournamentsTextResponseParams]) -> str: ...
    @overload
    async def tournaments(self, **params: Unpack[WtaTournamentsDefaultParams]) -> WtaTournamentsResponse: ...
    @overload
    async def tournament_winners(self, **params: Unpack[WtaTournamentWinnersStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_winners(self, **params: Unpack[WtaTournamentWinnersTextResponseParams]) -> str: ...
    @overload
    async def tournament_winners(self, **params: Unpack[WtaTournamentWinnersDefaultParams]) -> WtaTournamentWinnersResponse: ...
    @overload
    async def tournament(self, **params: Unpack[WtaTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament(self, **params: Unpack[WtaTournamentTextResponseParams]) -> str: ...
    @overload
    async def tournament(self, **params: Unpack[WtaTournamentDefaultParams]) -> WtaTournamentResponse: ...
    @overload
    async def tournament_draws(self, **params: Unpack[WtaTournamentDrawsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_draws(self, **params: Unpack[WtaTournamentDrawsTextResponseParams]) -> str: ...
    @overload
    async def tournament_draws(self, **params: Unpack[WtaTournamentDrawsDefaultParams]) -> WtaTournamentDrawsResponse: ...
    @overload
    async def tournament_matches(self, **params: Unpack[WtaTournamentMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_matches(self, **params: Unpack[WtaTournamentMatchesTextResponseParams]) -> str: ...
    @overload
    async def tournament_matches(self, **params: Unpack[WtaTournamentMatchesDefaultParams]) -> WtaTournamentMatchesResponse: ...
    @overload
    async def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointStreamParams]) -> BinaryIO: ...
    @overload
    async def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointTextResponseParams]) -> str: ...
    @overload
    async def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointDefaultParams]) -> WtaMatchPointByPointResponse: ...
    @overload
    async def match_stats(self, **params: Unpack[WtaMatchStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def match_stats(self, **params: Unpack[WtaMatchStatsTextResponseParams]) -> str: ...
    @overload
    async def match_stats(self, **params: Unpack[WtaMatchStatsDefaultParams]) -> WtaMatchStatsResponse: ...
    @overload
    async def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayTextResponseParams]) -> str: ...
    @overload
    async def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayDefaultParams]) -> WtaTournamentOrderOfPlayResponse: ...
    @overload
    async def tournament_players(self, **params: Unpack[WtaTournamentPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_players(self, **params: Unpack[WtaTournamentPlayersTextResponseParams]) -> str: ...
    @overload
    async def tournament_players(self, **params: Unpack[WtaTournamentPlayersDefaultParams]) -> WtaTournamentPlayersResponse: ...
    @overload
    async def tournament_standings(self, **params: Unpack[WtaTournamentStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_standings(self, **params: Unpack[WtaTournamentStandingsTextResponseParams]) -> str: ...
    @overload
    async def tournament_standings(self, **params: Unpack[WtaTournamentStandingsDefaultParams]) -> WtaTournamentStandingsResponse: ...

class _AsyncWtaGroup:
    @overload
    async def coaches(self, **params: Unpack[WtaCoachesStreamParams]) -> BinaryIO: ...
    @overload
    async def coaches(self, **params: Unpack[WtaCoachesTextResponseParams]) -> str: ...
    @overload
    async def coaches(self, **params: Unpack[WtaCoachesDefaultParams]) -> WtaCoachesResponse: ...
    @overload
    async def coach(self, **params: Unpack[WtaCoachStreamParams]) -> BinaryIO: ...
    @overload
    async def coach(self, **params: Unpack[WtaCoachTextResponseParams]) -> str: ...
    @overload
    async def coach(self, **params: Unpack[WtaCoachDefaultParams]) -> WtaCoachResponse: ...
    @overload
    async def countries(self, **params: Unpack[WtaCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def countries(self, **params: Unpack[WtaCountriesTextResponseParams]) -> str: ...
    @overload
    async def countries(self, **params: Unpack[WtaCountriesDefaultParams]) -> WtaCountriesResponse: ...
    @overload
    async def match_states(self, **params: Unpack[WtaMatchStatesStreamParams]) -> BinaryIO: ...
    @overload
    async def match_states(self, **params: Unpack[WtaMatchStatesTextResponseParams]) -> str: ...
    @overload
    async def match_states(self, **params: Unpack[WtaMatchStatesDefaultParams]) -> WtaMatchStatesResponse: ...
    @overload
    async def player_search(self, **params: Unpack[WtaPlayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def player_search(self, **params: Unpack[WtaPlayerSearchTextResponseParams]) -> str: ...
    @overload
    async def player_search(self, **params: Unpack[WtaPlayerSearchDefaultParams]) -> WtaPlayerSearchResponse: ...
    @overload
    async def player(self, **params: Unpack[WtaPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[WtaPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[WtaPlayerDefaultParams]) -> WtaPlayerResponse: ...
    @overload
    async def player_detailed(self, **params: Unpack[WtaPlayerDetailedStreamParams]) -> BinaryIO: ...
    @overload
    async def player_detailed(self, **params: Unpack[WtaPlayerDetailedTextResponseParams]) -> str: ...
    @overload
    async def player_detailed(self, **params: Unpack[WtaPlayerDetailedDefaultParams]) -> WtaPlayerDetailedResponse: ...
    @overload
    async def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadStreamParams]) -> BinaryIO: ...
    @overload
    async def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadTextResponseParams]) -> str: ...
    @overload
    async def player_head_to_head(self, **params: Unpack[WtaPlayerHeadToHeadDefaultParams]) -> WtaPlayerHeadToHeadResponse: ...
    @overload
    async def player_matches(self, **params: Unpack[WtaPlayerMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def player_matches(self, **params: Unpack[WtaPlayerMatchesTextResponseParams]) -> str: ...
    @overload
    async def player_matches(self, **params: Unpack[WtaPlayerMatchesDefaultParams]) -> WtaPlayerMatchesResponse: ...
    @overload
    async def player_performance(self, **params: Unpack[WtaPlayerPerformanceStreamParams]) -> BinaryIO: ...
    @overload
    async def player_performance(self, **params: Unpack[WtaPlayerPerformanceTextResponseParams]) -> str: ...
    @overload
    async def player_performance(self, **params: Unpack[WtaPlayerPerformanceDefaultParams]) -> WtaPlayerPerformanceResponse: ...
    @overload
    async def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryTextResponseParams]) -> str: ...
    @overload
    async def player_ranking_history(self, **params: Unpack[WtaPlayerRankingHistoryDefaultParams]) -> WtaPlayerRankingHistoryResponse: ...
    @overload
    async def player_records(self, **params: Unpack[WtaPlayerRecordsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_records(self, **params: Unpack[WtaPlayerRecordsTextResponseParams]) -> str: ...
    @overload
    async def player_records(self, **params: Unpack[WtaPlayerRecordsDefaultParams]) -> WtaPlayerRecordsResponse: ...
    @overload
    async def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsStreamParams]) -> BinaryIO: ...
    @overload
    async def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsTextResponseParams]) -> str: ...
    @overload
    async def player_tournament_groups(self, **params: Unpack[WtaPlayerTournamentGroupsDefaultParams]) -> WtaPlayerTournamentGroupsResponse: ...
    @overload
    async def player_year(self, **params: Unpack[WtaPlayerYearStreamParams]) -> BinaryIO: ...
    @overload
    async def player_year(self, **params: Unpack[WtaPlayerYearTextResponseParams]) -> str: ...
    @overload
    async def player_year(self, **params: Unpack[WtaPlayerYearDefaultParams]) -> WtaPlayerYearResponse: ...
    @overload
    async def rankings(self, **params: Unpack[WtaRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[WtaRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[WtaRankingsDefaultParams]) -> WtaRankingsResponse: ...
    @overload
    async def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsTextResponseParams]) -> str: ...
    @overload
    async def season_stats_options(self, **params: Unpack[WtaSeasonStatsOptionsDefaultParams]) -> WtaSeasonStatsOptionsResponse: ...
    @overload
    async def season_stats(self, **params: Unpack[WtaSeasonStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_stats(self, **params: Unpack[WtaSeasonStatsTextResponseParams]) -> str: ...
    @overload
    async def season_stats(self, **params: Unpack[WtaSeasonStatsDefaultParams]) -> WtaSeasonStatsResponse: ...
    @overload
    async def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsTextResponseParams]) -> str: ...
    @overload
    async def tournament_seasons(self, **params: Unpack[WtaTournamentSeasonsDefaultParams]) -> WtaTournamentSeasonsResponse: ...
    @overload
    async def tournaments(self, **params: Unpack[WtaTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments(self, **params: Unpack[WtaTournamentsTextResponseParams]) -> str: ...
    @overload
    async def tournaments(self, **params: Unpack[WtaTournamentsDefaultParams]) -> WtaTournamentsResponse: ...
    @overload
    async def tournament_winners(self, **params: Unpack[WtaTournamentWinnersStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_winners(self, **params: Unpack[WtaTournamentWinnersTextResponseParams]) -> str: ...
    @overload
    async def tournament_winners(self, **params: Unpack[WtaTournamentWinnersDefaultParams]) -> WtaTournamentWinnersResponse: ...
    @overload
    async def tournament(self, **params: Unpack[WtaTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament(self, **params: Unpack[WtaTournamentTextResponseParams]) -> str: ...
    @overload
    async def tournament(self, **params: Unpack[WtaTournamentDefaultParams]) -> WtaTournamentResponse: ...
    @overload
    async def tournament_draws(self, **params: Unpack[WtaTournamentDrawsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_draws(self, **params: Unpack[WtaTournamentDrawsTextResponseParams]) -> str: ...
    @overload
    async def tournament_draws(self, **params: Unpack[WtaTournamentDrawsDefaultParams]) -> WtaTournamentDrawsResponse: ...
    @overload
    async def tournament_matches(self, **params: Unpack[WtaTournamentMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_matches(self, **params: Unpack[WtaTournamentMatchesTextResponseParams]) -> str: ...
    @overload
    async def tournament_matches(self, **params: Unpack[WtaTournamentMatchesDefaultParams]) -> WtaTournamentMatchesResponse: ...
    @overload
    async def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointStreamParams]) -> BinaryIO: ...
    @overload
    async def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointTextResponseParams]) -> str: ...
    @overload
    async def match_point_by_point(self, **params: Unpack[WtaMatchPointByPointDefaultParams]) -> WtaMatchPointByPointResponse: ...
    @overload
    async def match_stats(self, **params: Unpack[WtaMatchStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def match_stats(self, **params: Unpack[WtaMatchStatsTextResponseParams]) -> str: ...
    @overload
    async def match_stats(self, **params: Unpack[WtaMatchStatsDefaultParams]) -> WtaMatchStatsResponse: ...
    @overload
    async def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayTextResponseParams]) -> str: ...
    @overload
    async def tournament_order_of_play(self, **params: Unpack[WtaTournamentOrderOfPlayDefaultParams]) -> WtaTournamentOrderOfPlayResponse: ...
    @overload
    async def tournament_players(self, **params: Unpack[WtaTournamentPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_players(self, **params: Unpack[WtaTournamentPlayersTextResponseParams]) -> str: ...
    @overload
    async def tournament_players(self, **params: Unpack[WtaTournamentPlayersDefaultParams]) -> WtaTournamentPlayersResponse: ...
    @overload
    async def tournament_standings(self, **params: Unpack[WtaTournamentStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_standings(self, **params: Unpack[WtaTournamentStandingsTextResponseParams]) -> str: ...
    @overload
    async def tournament_standings(self, **params: Unpack[WtaTournamentStandingsDefaultParams]) -> WtaTournamentStandingsResponse: ...

WtaCoachesDefaultParams = TypedDict('WtaCoachesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
}, total=False)

WtaCoachesTextResponseParams = TypedDict('WtaCoachesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
}, total=False)

WtaCoachesStreamParams = TypedDict('WtaCoachesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
}, total=False)

WtaCoachDefaultParams = TypedDict('WtaCoachDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

WtaCoachTextResponseParams = TypedDict('WtaCoachTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

WtaCoachStreamParams = TypedDict('WtaCoachStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

WtaCountriesDefaultParams = TypedDict('WtaCountriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

WtaCountriesTextResponseParams = TypedDict('WtaCountriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

WtaCountriesStreamParams = TypedDict('WtaCountriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

WtaMatchStatesDefaultParams = TypedDict('WtaMatchStatesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

WtaMatchStatesTextResponseParams = TypedDict('WtaMatchStatesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

WtaMatchStatesStreamParams = TypedDict('WtaMatchStatesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

WtaPlayerSearchDefaultParams = TypedDict('WtaPlayerSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'nationality': NotRequired[str],
    'sort': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

WtaPlayerSearchTextResponseParams = TypedDict('WtaPlayerSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'nationality': NotRequired[str],
    'sort': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

WtaPlayerSearchStreamParams = TypedDict('WtaPlayerSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'nationality': NotRequired[str],
    'sort': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

WtaPlayerDefaultParams = TypedDict('WtaPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

WtaPlayerTextResponseParams = TypedDict('WtaPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

WtaPlayerStreamParams = TypedDict('WtaPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

WtaPlayerDetailedDefaultParams = TypedDict('WtaPlayerDetailedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

WtaPlayerDetailedTextResponseParams = TypedDict('WtaPlayerDetailedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

WtaPlayerDetailedStreamParams = TypedDict('WtaPlayerDetailedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

WtaPlayerHeadToHeadDefaultParams = TypedDict('WtaPlayerHeadToHeadDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'opponent_id': Required[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerHeadToHeadTextResponseParams = TypedDict('WtaPlayerHeadToHeadTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'opponent_id': Required[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerHeadToHeadStreamParams = TypedDict('WtaPlayerHeadToHeadStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'opponent_id': Required[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerMatchesDefaultParams = TypedDict('WtaPlayerMatchesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'type': NotRequired[Literal['S', 'D']],
    'year': NotRequired[int],
    'tournament_group_id': NotRequired[int],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerMatchesTextResponseParams = TypedDict('WtaPlayerMatchesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'type': NotRequired[Literal['S', 'D']],
    'year': NotRequired[int],
    'tournament_group_id': NotRequired[int],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerMatchesStreamParams = TypedDict('WtaPlayerMatchesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
    'type': NotRequired[Literal['S', 'D']],
    'year': NotRequired[int],
    'tournament_group_id': NotRequired[int],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerPerformanceDefaultParams = TypedDict('WtaPlayerPerformanceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

WtaPlayerPerformanceTextResponseParams = TypedDict('WtaPlayerPerformanceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

WtaPlayerPerformanceStreamParams = TypedDict('WtaPlayerPerformanceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

WtaPlayerRankingHistoryDefaultParams = TypedDict('WtaPlayerRankingHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'aggregation': NotRequired[list[Literal['weekly', 'yearly', 'yearlyTopRank']]],
}, total=False)

WtaPlayerRankingHistoryTextResponseParams = TypedDict('WtaPlayerRankingHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'aggregation': NotRequired[list[Literal['weekly', 'yearly', 'yearlyTopRank']]],
}, total=False)

WtaPlayerRankingHistoryStreamParams = TypedDict('WtaPlayerRankingHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'aggregation': NotRequired[list[Literal['weekly', 'yearly', 'yearlyTopRank']]],
}, total=False)

WtaPlayerRecordsDefaultParams = TypedDict('WtaPlayerRecordsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'type': NotRequired[Literal['S', 'D']],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'level': NotRequired[Literal['Grand Slam', 'WTA 1000', 'WTA 500', 'WTA 250', 'WTA 125', 'Finals', 'Other']],
}, total=False)

WtaPlayerRecordsTextResponseParams = TypedDict('WtaPlayerRecordsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'type': NotRequired[Literal['S', 'D']],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'level': NotRequired[Literal['Grand Slam', 'WTA 1000', 'WTA 500', 'WTA 250', 'WTA 125', 'Finals', 'Other']],
}, total=False)

WtaPlayerRecordsStreamParams = TypedDict('WtaPlayerRecordsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'type': NotRequired[Literal['S', 'D']],
    'surface': NotRequired[Literal['hard', 'clay', 'grass', 'carpet']],
    'level': NotRequired[Literal['Grand Slam', 'WTA 1000', 'WTA 500', 'WTA 250', 'WTA 125', 'Finals', 'Other']],
}, total=False)

WtaPlayerTournamentGroupsDefaultParams = TypedDict('WtaPlayerTournamentGroupsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'year': NotRequired[int],
}, total=False)

WtaPlayerTournamentGroupsTextResponseParams = TypedDict('WtaPlayerTournamentGroupsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'year': NotRequired[int],
}, total=False)

WtaPlayerTournamentGroupsStreamParams = TypedDict('WtaPlayerTournamentGroupsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'year': NotRequired[int],
}, total=False)

WtaPlayerYearDefaultParams = TypedDict('WtaPlayerYearDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'year': Required[int],
    'surface': NotRequired[Literal['hard', 'clay', 'grass']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerYearTextResponseParams = TypedDict('WtaPlayerYearTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'year': Required[int],
    'surface': NotRequired[Literal['hard', 'clay', 'grass']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaPlayerYearStreamParams = TypedDict('WtaPlayerYearStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'year': Required[int],
    'surface': NotRequired[Literal['hard', 'clay', 'grass']],
    'finals_only': NotRequired[bool],
}, total=False)

WtaRankingsDefaultParams = TypedDict('WtaRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'view': Required[Literal['singles', 'doubles', 'race-singles', 'race-doubles']],
    'country': NotRequired[str],
    'at': NotRequired[str],
    'type': NotRequired[Literal['rankSingles', 'rankDoubles', 'RankChampSingles', 'LastName', 'BirthDate', 'TournCountSingles', 'TournCountDoubles', 'TournCountChamps', 'PointsSingles', 'PointsDoubles', 'PointsChamps', 'rank', 'points']],
    'sort': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

WtaRankingsTextResponseParams = TypedDict('WtaRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'view': Required[Literal['singles', 'doubles', 'race-singles', 'race-doubles']],
    'country': NotRequired[str],
    'at': NotRequired[str],
    'type': NotRequired[Literal['rankSingles', 'rankDoubles', 'RankChampSingles', 'LastName', 'BirthDate', 'TournCountSingles', 'TournCountDoubles', 'TournCountChamps', 'PointsSingles', 'PointsDoubles', 'PointsChamps', 'rank', 'points']],
    'sort': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

WtaRankingsStreamParams = TypedDict('WtaRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'view': Required[Literal['singles', 'doubles', 'race-singles', 'race-doubles']],
    'country': NotRequired[str],
    'at': NotRequired[str],
    'type': NotRequired[Literal['rankSingles', 'rankDoubles', 'RankChampSingles', 'LastName', 'BirthDate', 'TournCountSingles', 'TournCountDoubles', 'TournCountChamps', 'PointsSingles', 'PointsDoubles', 'PointsChamps', 'rank', 'points']],
    'sort': NotRequired[Literal['asc', 'desc']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

WtaSeasonStatsOptionsDefaultParams = TypedDict('WtaSeasonStatsOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

WtaSeasonStatsOptionsTextResponseParams = TypedDict('WtaSeasonStatsOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

WtaSeasonStatsOptionsStreamParams = TypedDict('WtaSeasonStatsOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

WtaSeasonStatsDefaultParams = TypedDict('WtaSeasonStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[int],
    'metric': Required[Literal['Current_Rank', 'MatchCount', 'Aces', 'Double_Faults', 'first_serve_percent', 'first_serve_won_percent', 'second_serve_won_percent', 'service_points_won_percent', 'breakpoint_saved_percent', 'service_games_won_percent', 'first_return_percent', 'second_return_percent', 'return_games_won_percent', 'breakpoint_converted_percent', 'return_points_won_percent']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
}, total=False)

WtaSeasonStatsTextResponseParams = TypedDict('WtaSeasonStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[int],
    'metric': Required[Literal['Current_Rank', 'MatchCount', 'Aces', 'Double_Faults', 'first_serve_percent', 'first_serve_won_percent', 'second_serve_won_percent', 'service_points_won_percent', 'breakpoint_saved_percent', 'service_games_won_percent', 'first_return_percent', 'second_return_percent', 'return_games_won_percent', 'breakpoint_converted_percent', 'return_points_won_percent']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
}, total=False)

WtaSeasonStatsStreamParams = TypedDict('WtaSeasonStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[int],
    'metric': Required[Literal['Current_Rank', 'MatchCount', 'Aces', 'Double_Faults', 'first_serve_percent', 'first_serve_won_percent', 'second_serve_won_percent', 'service_points_won_percent', 'breakpoint_saved_percent', 'service_games_won_percent', 'first_return_percent', 'second_return_percent', 'return_games_won_percent', 'breakpoint_converted_percent', 'return_points_won_percent']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['asc', 'desc']],
}, total=False)

WtaTournamentSeasonsDefaultParams = TypedDict('WtaTournamentSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

WtaTournamentSeasonsTextResponseParams = TypedDict('WtaTournamentSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

WtaTournamentSeasonsStreamParams = TypedDict('WtaTournamentSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

WtaTournamentsDefaultParams = TypedDict('WtaTournamentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page_size': NotRequired[int],
    'level': NotRequired[list[Literal['WTA 500', 'WTA 250', 'Grand Slam', 'WTA 1000', 'Finals', 'International', 'Premier', 'Premier 5', 'Premier Mandatory', 'ITF', 'WTA 125']]],
    'surface': NotRequired[list[Literal['Hard', 'Clay', 'Grass', 'Carpet']]],
    'page': NotRequired[int],
}, total=False)

WtaTournamentsTextResponseParams = TypedDict('WtaTournamentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page_size': NotRequired[int],
    'level': NotRequired[list[Literal['WTA 500', 'WTA 250', 'Grand Slam', 'WTA 1000', 'Finals', 'International', 'Premier', 'Premier 5', 'Premier Mandatory', 'ITF', 'WTA 125']]],
    'surface': NotRequired[list[Literal['Hard', 'Clay', 'Grass', 'Carpet']]],
    'page': NotRequired[int],
}, total=False)

WtaTournamentsStreamParams = TypedDict('WtaTournamentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'page_size': NotRequired[int],
    'level': NotRequired[list[Literal['WTA 500', 'WTA 250', 'Grand Slam', 'WTA 1000', 'Finals', 'International', 'Premier', 'Premier 5', 'Premier Mandatory', 'ITF', 'WTA 125']]],
    'surface': NotRequired[list[Literal['Hard', 'Clay', 'Grass', 'Carpet']]],
    'page': NotRequired[int],
}, total=False)

WtaTournamentWinnersDefaultParams = TypedDict('WtaTournamentWinnersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': NotRequired[int],
}, total=False)

WtaTournamentWinnersTextResponseParams = TypedDict('WtaTournamentWinnersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': NotRequired[int],
}, total=False)

WtaTournamentWinnersStreamParams = TypedDict('WtaTournamentWinnersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': NotRequired[int],
}, total=False)

WtaTournamentDefaultParams = TypedDict('WtaTournamentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentTextResponseParams = TypedDict('WtaTournamentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentStreamParams = TypedDict('WtaTournamentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentDrawsDefaultParams = TypedDict('WtaTournamentDrawsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentDrawsTextResponseParams = TypedDict('WtaTournamentDrawsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentDrawsStreamParams = TypedDict('WtaTournamentDrawsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentMatchesDefaultParams = TypedDict('WtaTournamentMatchesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': Required[int],
    'states': NotRequired[str],
}, total=False)

WtaTournamentMatchesTextResponseParams = TypedDict('WtaTournamentMatchesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': Required[int],
    'states': NotRequired[str],
}, total=False)

WtaTournamentMatchesStreamParams = TypedDict('WtaTournamentMatchesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': Required[int],
    'states': NotRequired[str],
}, total=False)

WtaMatchPointByPointDefaultParams = TypedDict('WtaMatchPointByPointDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': Required[int],
    'match_id': Required[str],
}, total=False)

WtaMatchPointByPointTextResponseParams = TypedDict('WtaMatchPointByPointTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': Required[int],
    'match_id': Required[str],
}, total=False)

WtaMatchPointByPointStreamParams = TypedDict('WtaMatchPointByPointStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': Required[int],
    'match_id': Required[str],
}, total=False)

WtaMatchStatsDefaultParams = TypedDict('WtaMatchStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': Required[int],
    'match_id': Required[str],
}, total=False)

WtaMatchStatsTextResponseParams = TypedDict('WtaMatchStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': Required[int],
    'match_id': Required[str],
}, total=False)

WtaMatchStatsStreamParams = TypedDict('WtaMatchStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': Required[int],
    'match_id': Required[str],
}, total=False)

WtaTournamentOrderOfPlayDefaultParams = TypedDict('WtaTournamentOrderOfPlayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentOrderOfPlayTextResponseParams = TypedDict('WtaTournamentOrderOfPlayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentOrderOfPlayStreamParams = TypedDict('WtaTournamentOrderOfPlayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentPlayersDefaultParams = TypedDict('WtaTournamentPlayersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentPlayersTextResponseParams = TypedDict('WtaTournamentPlayersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentPlayersStreamParams = TypedDict('WtaTournamentPlayersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentStandingsDefaultParams = TypedDict('WtaTournamentStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentStandingsTextResponseParams = TypedDict('WtaTournamentStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)

WtaTournamentStandingsStreamParams = TypedDict('WtaTournamentStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[int],
    'year': Required[int],
}, total=False)
