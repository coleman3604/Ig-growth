# Instagram Growth Assistant

A compliant content-planning and account-metrics dashboard for **@premiumcoalandfirewood**.

## Features
- Weekly content plan for feed posts, Stories and Reels.
- Live Instagram profile metrics from Meta's official Graph API when connected.
- Clear connection status; no sample/demo account metrics are shown.
- Publishing remains under your control. No fake followers, follow/unfollow bots, scraping, spam, or password collection.

## Requirements
- An Instagram Professional account (Business or Creator).
- A Meta developer app configured for the Instagram Graph API.
- An Instagram professional account ID and valid access token with required permissions. Available fields depend on Meta API access and permissions.

## Configure on Render
Open the Render service's Environment settings and add:
- `IG_USER_ID`: the Instagram professional account ID.
- `META_ACCESS_TOKEN`: a valid access token for that account.
- `GRAPH_API_VERSION`: optional; defaults to `v23.0`.

Save the variables and allow Render to redeploy. Keep the token secret: never put it in GitHub, source code, screenshots, or chat messages. Rotate it immediately if exposed.

## Local development
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

## Important
The dashboard currently reads profile username, follower count and media count. It does not yet publish posts or retrieve every Insights metric. Meta API access requires the correct app configuration, account connection and permissions. Review every post before publishing. See the official [Instagram Platform documentation](https://developers.facebook.com/docs/instagram-platform/).

## License
MIT
