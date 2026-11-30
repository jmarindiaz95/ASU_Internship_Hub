# Public presentation deployment

Use Render's **New > Blueprint** with this repository and `render.yaml`. Review that both resources use the **Free** plan, then deploy. The blueprint creates the Docker web service and an independent PostGIS database. Initialization and source collection start automatically. Results take a few minutes to arrive.

Open the web service's HTTPS URL when its status is **Live**. Test `/api/health`, the career filters, map, and transit overlays. The hosted database starts empty; local Mac data is not uploaded.

The URL works while your Mac is off. Free web services sleep after 15 idle minutes and can take about a minute to reopen; scheduled collection pauses during sleep and checks due sources on startup. Free Render databases expire after 30 days, so this is a short-term presentation setup. For continuous collection or longer availability, upgrade the appropriate services before expiry.

The generated Render hostname is allowed automatically. For a custom domain, add its hostname to the `TRUSTED_HOSTS` environment variable. `URL_SCHEME=https` preserves same-origin refresh checks behind Render's HTTPS endpoint. Native and local Docker startup retain HTTP by default.
