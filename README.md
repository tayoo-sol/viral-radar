# Viral Radar
What's exploding right now — X trends (Indonesia + worldwide), TikTok FYP, Google Trends ID, Shopee viral products, YouTube viral. Built for Mindcase Break the Feed. Powered by Mindcase API.

- `fetch.py` — pulls fresh data via Mindcase API into `data.json` (API key stays server-side in Secure Vault, never in frontend).
- `index.html` — static site, renders `data.json`.
- `refresh.sh` — fetch + commit + push (GitHub Pages redeploys). Run from cron, e.g. every 6 hours.
