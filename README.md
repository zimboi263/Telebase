# Telebase

Telebase is a visual interface for documentaries — every kind of documentary ever made, gathered in one place to browse, search, and build a watchlist.

One membership: **Telebase Membership, $10/month**, billed monthly, cancel anytime. Telebase is a subscription business, not an affiliate site.

## Categories

Racketeering, Espionage, Sports, Championship Teams, Celebrities & Icons, Nature, and History — 20 landmark titles in the first edition, including *Fear City*, *Citizenfour*, *The Last Dance*, *Amy*, *Planet Earth II*, and *Apollo 11*.

## What's in this repo

- `site/` — the Telebase web interface (static site). Open `site/index.html` in a browser, or host the folder on any static host. Search, category browsing, title details, Spotlight, Collections, Surprise Me, and My List.
- `streamlit/` — the Telebase Python/Streamlit version. Run it with:

```bash
pip install -r streamlit/requirements.txt
streamlit run streamlit/app.py
```

## Status

- First version live; $10/month membership presented on the site.
- Payments via Stripe checkout (test mode while Stripe activation is completed).
- My List in the static and Streamlit versions is session-only; the server version saves it persistently.

Built by Darren Shingai Gasura.
