# Instagram Growth Assistant

A compliant toolkit for planning and measuring organic growth for **@premiumcoalandfirewood**.

## What it does
- Creates a weekly content plan for feed posts and Reels.
- Generates caption and hashtag drafts from your product/service details.
- Tracks follower count, reach, profile visits and engagement when Meta API permissions provide those metrics.
- Keeps publishing under your control; no fake followers, follow/unfollow bots, scraping, spam, or password collection.

## Requirements
- Python 3.10+
- A Meta developer app and an Instagram Professional account (Business or Creator) for API analytics/publishing.
- The required Instagram Graph API permissions and a valid access token. API access and metrics vary by account type, permissions and Meta review status.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```
Open http://127.0.0.1:5000.

The dashboard works in demo mode without credentials. Add Meta credentials to `.env` only when you have configured the official Meta API. Never commit real tokens or passwords.

## Configuration
See `.env.example`. Set `IG_USER_ID`, `META_ACCESS_TOKEN`, and optionally `GRAPH_API_VERSION`. Use a long-lived token with only the permissions your Meta app has been approved for.

## Important
This project supports authentic, policy-compliant audience growth. It does not promise a follower count or automate engagement. Review every post before publishing. Meta API capabilities and eligibility can change; consult the official [Instagram Platform documentation](https://developers.facebook.com/docs/instagram-platform/).

## License
MIT
