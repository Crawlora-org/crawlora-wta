import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class WTAClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-wta-js/0.1.0" });
    this["coaches"] = (...args) => this.request("wta-coaches", ...args);
    this["coach"] = (...args) => this.request("wta-coach", ...args);
    this["countries"] = (...args) => this.request("wta-countries", ...args);
    this["matchStates"] = (...args) => this.request("wta-match-states", ...args);
    this["playerSearch"] = (...args) => this.request("wta-player-search", ...args);
    this["player"] = (...args) => this.request("wta-player", ...args);
    this["playerDetailed"] = (...args) => this.request("wta-player-detailed", ...args);
    this["playerHeadToHead"] = (...args) => this.request("wta-player-head-to-head", ...args);
    this["playerMatches"] = (...args) => this.request("wta-player-matches", ...args);
    this["playerPerformance"] = (...args) => this.request("wta-player-performance", ...args);
    this["playerRankingHistory"] = (...args) => this.request("wta-player-ranking-history", ...args);
    this["playerRecords"] = (...args) => this.request("wta-player-records", ...args);
    this["playerTournamentGroups"] = (...args) => this.request("wta-player-tournament-groups", ...args);
    this["playerYear"] = (...args) => this.request("wta-player-year", ...args);
    this["rankings"] = (...args) => this.request("wta-rankings", ...args);
    this["seasonStatsOptions"] = (...args) => this.request("wta-season-stats-options", ...args);
    this["seasonStats"] = (...args) => this.request("wta-season-stats", ...args);
    this["tournamentSeasons"] = (...args) => this.request("wta-tournament-seasons", ...args);
    this["tournaments"] = (...args) => this.request("wta-tournaments", ...args);
    this["tournamentWinners"] = (...args) => this.request("wta-tournament-winners", ...args);
    this["tournament"] = (...args) => this.request("wta-tournament", ...args);
    this["tournamentDraws"] = (...args) => this.request("wta-tournament-draws", ...args);
    this["tournamentMatches"] = (...args) => this.request("wta-tournament-matches", ...args);
    this["matchPointByPoint"] = (...args) => this.request("wta-match-point-by-point", ...args);
    this["matchStats"] = (...args) => this.request("wta-match-stats", ...args);
    this["tournamentOrderOfPlay"] = (...args) => this.request("wta-tournament-order-of-play", ...args);
    this["tournamentPlayers"] = (...args) => this.request("wta-tournament-players", ...args);
    this["tournamentStandings"] = (...args) => this.request("wta-tournament-standings", ...args);
  }
}

export { WTAClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default WTAClient;
