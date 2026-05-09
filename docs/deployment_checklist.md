## Pre-deployment Checks

Before deploying to Azure:

- Confirm no `.env` files are committed.
- Confirm no access tokens or Azure credentials are committed.
- Confirm `node_modules/` and virtual environments are ignored.
- Confirm the backend starts locally.
- Confirm the frontend starts locally.
- Confirm the final URL is added to `url.txt` only after deployment works.