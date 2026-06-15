## Pre-deployment Checks

Before deploying to Azure:

- Confirm no `.env` files are committed.
- Confirm no access tokens or Azure credentials are committed.
- Confirm `node_modules/` and virtual environments are ignored.
- Confirm the backend starts locally.
- Confirm the frontend starts locally.
- Confirm the final URL is added to `url.txt` only after deployment works.


## Azure Deployment Plan

The chatbot should only be deployed after the local version works correctly from the `main` branch.

### Deployment source

* Deploy from `main` only.
* Do not deploy from a personal feature branch.
* Make sure the latest merged version includes the working backend, frontend, reset, export, and health route.

### Backend deployment notes

* The backend is implemented with Python and Flask.
* The backend must install dependencies from `backend/requirements.txt`.
* The deployed backend should expose the Socket.IO endpoint used by the frontend.
* The `/health` route should be tested after deployment to confirm the backend is running.
* Environment-specific settings such as port or allowed origins should be checked before deployment.
* No secrets, API keys, access tokens, or Azure credentials should be committed to the repository.

### Frontend deployment notes

* The frontend should be built only after the local version works.
* Before deployment, run the frontend build command inside the `frontend` folder.
* The frontend must connect to the deployed backend URL, not only the local backend.
* The deployed public URL should use HTTPS.

### URL file rule

The `url.txt` file must stay as a placeholder until the real deployed Azure URL is working and tested.

After deployment is verified, `url.txt` should be updated with the final public HTTPS URL.
