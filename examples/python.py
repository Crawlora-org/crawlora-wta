import os

from crawlora_wta import WTAClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with WTAClient(api_key=api_key) as client:
    player_search = client.player_search(q='Swiatek', page_size=3)
    print('player_search', player_search)
    rankings = client.rankings(view='singles', page_size=3)
    print('rankings', rankings)
