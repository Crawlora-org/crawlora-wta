import { WTAClient } from "../src/index.js";

const client = new WTAClient({ apiKey: "test-key" });
void client.coach({"id": 1});
void client.request("wta-coach", {"id": 1});
const streamResponse: Promise<Response> = client.request("wta-coach", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("wta-coach", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.coach({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("wta-coach", {"id": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("wta-coach", {"id": 1}, { responseType: "text" });
void rawText;


void client.coaches();
void client.request("wta-coaches");
// @ts-expect-error The selected operation requires its documented params.
void client.coach();
