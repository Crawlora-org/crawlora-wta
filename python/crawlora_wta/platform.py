"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class WTAClient(CrawloraClient):
    """Synchronous WTA API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-wta-python/0.1.0')
        super().__init__(*args, **kwargs)

    def coaches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-coaches', params, response_type=response_type, timeout=timeout, headers=headers)

    def coach(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-coach', params, response_type=response_type, timeout=timeout, headers=headers)

    def countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    def match_states(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-match-states', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_detailed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-detailed', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_head_to_head(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-head-to-head', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_matches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-matches', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_performance(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-performance', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_ranking_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-ranking-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_records(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-records', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_tournament_groups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-tournament-groups', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_year(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-player-year', params, response_type=response_type, timeout=timeout, headers=headers)

    def rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    def season_stats_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-season-stats-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def season_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-season-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournament-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_winners(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournament-winners', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_draws(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournament-draws', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_matches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournament-matches', params, response_type=response_type, timeout=timeout, headers=headers)

    def match_point_by_point(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-match-point-by-point', params, response_type=response_type, timeout=timeout, headers=headers)

    def match_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-match-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_order_of_play(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournament-order-of-play', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournament-players', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('wta-tournament-standings', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncWTAClient(AsyncCrawloraClient):
    """Asynchronous WTA API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-wta-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def coaches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-coaches', params, response_type=response_type, timeout=timeout, headers=headers)

    async def coach(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-coach', params, response_type=response_type, timeout=timeout, headers=headers)

    async def countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def match_states(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-match-states', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_detailed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-detailed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_head_to_head(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-head-to-head', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_matches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-matches', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_performance(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-performance', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_ranking_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-ranking-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_records(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-records', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_tournament_groups(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-tournament-groups', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_year(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-player-year', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season_stats_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-season-stats-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-season-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournament-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_winners(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournament-winners', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_draws(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournament-draws', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_matches(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournament-matches', params, response_type=response_type, timeout=timeout, headers=headers)

    async def match_point_by_point(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-match-point-by-point', params, response_type=response_type, timeout=timeout, headers=headers)

    async def match_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-match-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_order_of_play(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournament-order-of-play', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournament-players', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('wta-tournament-standings', params, response_type=response_type, timeout=timeout, headers=headers)
