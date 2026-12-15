import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class WTAClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coaches(params?: OperationParamsMap["wta-coaches"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coach(params: OperationParamsMap["wta-coach"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  countries(params?: OperationParamsMap["wta-countries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  matchStates(params?: OperationParamsMap["wta-match-states"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerSearch(params?: OperationParamsMap["wta-player-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  player(params: OperationParamsMap["wta-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerDetailed(params: OperationParamsMap["wta-player-detailed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerHeadToHead(params: OperationParamsMap["wta-player-head-to-head"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerMatches(params: OperationParamsMap["wta-player-matches"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerPerformance(params: OperationParamsMap["wta-player-performance"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerRankingHistory(params: OperationParamsMap["wta-player-ranking-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerRecords(params: OperationParamsMap["wta-player-records"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerTournamentGroups(params: OperationParamsMap["wta-player-tournament-groups"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerYear(params: OperationParamsMap["wta-player-year"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rankings(params: OperationParamsMap["wta-rankings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonStatsOptions(params?: OperationParamsMap["wta-season-stats-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonStats(params: OperationParamsMap["wta-season-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentSeasons(params?: OperationParamsMap["wta-tournament-seasons"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournaments(params?: OperationParamsMap["wta-tournaments"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentWinners(params: OperationParamsMap["wta-tournament-winners"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournament(params: OperationParamsMap["wta-tournament"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentDraws(params: OperationParamsMap["wta-tournament-draws"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentMatches(params: OperationParamsMap["wta-tournament-matches"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  matchPointByPoint(params: OperationParamsMap["wta-match-point-by-point"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  matchStats(params: OperationParamsMap["wta-match-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentOrderOfPlay(params: OperationParamsMap["wta-tournament-order-of-play"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentPlayers(params: OperationParamsMap["wta-tournament-players"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentStandings(params: OperationParamsMap["wta-tournament-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coaches(params?: OperationParamsMap["wta-coaches"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coach(params: OperationParamsMap["wta-coach"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  countries(params?: OperationParamsMap["wta-countries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  matchStates(params?: OperationParamsMap["wta-match-states"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerSearch(params?: OperationParamsMap["wta-player-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  player(params: OperationParamsMap["wta-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerDetailed(params: OperationParamsMap["wta-player-detailed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerHeadToHead(params: OperationParamsMap["wta-player-head-to-head"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerMatches(params: OperationParamsMap["wta-player-matches"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerPerformance(params: OperationParamsMap["wta-player-performance"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerRankingHistory(params: OperationParamsMap["wta-player-ranking-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerRecords(params: OperationParamsMap["wta-player-records"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerTournamentGroups(params: OperationParamsMap["wta-player-tournament-groups"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerYear(params: OperationParamsMap["wta-player-year"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rankings(params: OperationParamsMap["wta-rankings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonStatsOptions(params?: OperationParamsMap["wta-season-stats-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonStats(params: OperationParamsMap["wta-season-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentSeasons(params?: OperationParamsMap["wta-tournament-seasons"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournaments(params?: OperationParamsMap["wta-tournaments"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentWinners(params: OperationParamsMap["wta-tournament-winners"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournament(params: OperationParamsMap["wta-tournament"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentDraws(params: OperationParamsMap["wta-tournament-draws"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentMatches(params: OperationParamsMap["wta-tournament-matches"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  matchPointByPoint(params: OperationParamsMap["wta-match-point-by-point"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  matchStats(params: OperationParamsMap["wta-match-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentOrderOfPlay(params: OperationParamsMap["wta-tournament-order-of-play"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentPlayers(params: OperationParamsMap["wta-tournament-players"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentStandings(params: OperationParamsMap["wta-tournament-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  coaches(...args: OperationRequestArgs<"wta-coaches">): Promise<OperationResponseMap["wta-coaches"]>;
  coach(...args: OperationRequestArgs<"wta-coach">): Promise<OperationResponseMap["wta-coach"]>;
  countries(...args: OperationRequestArgs<"wta-countries">): Promise<OperationResponseMap["wta-countries"]>;
  matchStates(...args: OperationRequestArgs<"wta-match-states">): Promise<OperationResponseMap["wta-match-states"]>;
  playerSearch(...args: OperationRequestArgs<"wta-player-search">): Promise<OperationResponseMap["wta-player-search"]>;
  player(...args: OperationRequestArgs<"wta-player">): Promise<OperationResponseMap["wta-player"]>;
  playerDetailed(...args: OperationRequestArgs<"wta-player-detailed">): Promise<OperationResponseMap["wta-player-detailed"]>;
  playerHeadToHead(...args: OperationRequestArgs<"wta-player-head-to-head">): Promise<OperationResponseMap["wta-player-head-to-head"]>;
  playerMatches(...args: OperationRequestArgs<"wta-player-matches">): Promise<OperationResponseMap["wta-player-matches"]>;
  playerPerformance(...args: OperationRequestArgs<"wta-player-performance">): Promise<OperationResponseMap["wta-player-performance"]>;
  playerRankingHistory(...args: OperationRequestArgs<"wta-player-ranking-history">): Promise<OperationResponseMap["wta-player-ranking-history"]>;
  playerRecords(...args: OperationRequestArgs<"wta-player-records">): Promise<OperationResponseMap["wta-player-records"]>;
  playerTournamentGroups(...args: OperationRequestArgs<"wta-player-tournament-groups">): Promise<OperationResponseMap["wta-player-tournament-groups"]>;
  playerYear(...args: OperationRequestArgs<"wta-player-year">): Promise<OperationResponseMap["wta-player-year"]>;
  rankings(...args: OperationRequestArgs<"wta-rankings">): Promise<OperationResponseMap["wta-rankings"]>;
  seasonStatsOptions(...args: OperationRequestArgs<"wta-season-stats-options">): Promise<OperationResponseMap["wta-season-stats-options"]>;
  seasonStats(...args: OperationRequestArgs<"wta-season-stats">): Promise<OperationResponseMap["wta-season-stats"]>;
  tournamentSeasons(...args: OperationRequestArgs<"wta-tournament-seasons">): Promise<OperationResponseMap["wta-tournament-seasons"]>;
  tournaments(...args: OperationRequestArgs<"wta-tournaments">): Promise<OperationResponseMap["wta-tournaments"]>;
  tournamentWinners(...args: OperationRequestArgs<"wta-tournament-winners">): Promise<OperationResponseMap["wta-tournament-winners"]>;
  tournament(...args: OperationRequestArgs<"wta-tournament">): Promise<OperationResponseMap["wta-tournament"]>;
  tournamentDraws(...args: OperationRequestArgs<"wta-tournament-draws">): Promise<OperationResponseMap["wta-tournament-draws"]>;
  tournamentMatches(...args: OperationRequestArgs<"wta-tournament-matches">): Promise<OperationResponseMap["wta-tournament-matches"]>;
  matchPointByPoint(...args: OperationRequestArgs<"wta-match-point-by-point">): Promise<OperationResponseMap["wta-match-point-by-point"]>;
  matchStats(...args: OperationRequestArgs<"wta-match-stats">): Promise<OperationResponseMap["wta-match-stats"]>;
  tournamentOrderOfPlay(...args: OperationRequestArgs<"wta-tournament-order-of-play">): Promise<OperationResponseMap["wta-tournament-order-of-play"]>;
  tournamentPlayers(...args: OperationRequestArgs<"wta-tournament-players">): Promise<OperationResponseMap["wta-tournament-players"]>;
  tournamentStandings(...args: OperationRequestArgs<"wta-tournament-standings">): Promise<OperationResponseMap["wta-tournament-standings"]>;
}
export { WTAClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default WTAClient;
