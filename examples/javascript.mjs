import { WTAClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new WTAClient({ apiKey });

  const playerSearch = await client.playerSearch({ q: "Swiatek", page_size: 3 });
  console.log("playerSearch", playerSearch);
  const rankings = await client.rankings({ view: "singles", page_size: 3 });
  console.log("rankings", rankings);
