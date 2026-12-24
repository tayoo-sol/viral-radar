#!/usr/bin/env python3
"""Fetch viral trends via Mindcase API -> data.json (key stays server-side)."""
import json, sys, datetime, os
sys.path.insert(0, os.path.expanduser("~/workspace/custom-connectors/custom.mindcase/bin"))
from mindcase import call
PREV = {}
try:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")) as f:
        PREV = json.load(f).get("sections") or {}
except Exception:
    pass
def run(path, params, limit=None, key=None):
    try:
        d = call(path, {"params": params})
    except Exception as e:
        print("ERR", path, type(e).__name__, str(e)[:200], "-> keep previous", key)
        return PREV.get(key, [])
    if "error" in d:
        print("ERR", path, str(d)[:300], "-> keep previous", key)
        return PREV.get(key, [])
    print(path, "rows:", d.get("returned"), "meta:", d.get("meta"))
    rows = d.get("data") or []
    return rows[:limit] if limit else rows
out = {"updatedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(), "sections": {}}
out["sections"]["x_indonesia"] = run("/v1/data/twitter/trends/run?wait=true",
    {"locations": ["indonesia"], "maxResults": 15}, key="x_indonesia")
out["sections"]["x_worldwide"] = run("/v1/data/twitter/trends/run?wait=true",
    {"locations": ["worldwide"], "maxResults": 10}, key="x_worldwide")
out["sections"]["tiktok"] = run("/v1/data/tiktok/posts/run?wait=true",
    {"hashtags": "fyp", "resultsPerPage": 12}, 12, key="tiktok")
out["sections"]["google_trends"] = run("/v1/data/google-trends/trends/run?wait=true",
    {"queries": ["viral", "tiktok", "shopee"], "country": "ID", "timeRange": "now 7-d"}, key="google_trends")
out["sections"]["shopee"] = run("/v1/data/shopee/products/run?wait=true",
    {"query": "viral", "country": "ID"}, 12, key="shopee")
out["sections"]["youtube"] = run("/v1/data/youtube/videos/run?wait=true",
    {"query": "viral indonesia", "maxResults": 8}, key="youtube")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json"), "w") as f:
    json.dump(out, f, ensure_ascii=False)
print("saved data.json", {k: len(v) for k, v in out["sections"].items()})
