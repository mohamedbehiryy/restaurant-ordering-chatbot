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



## Post-deployment Test Checklist

After the chatbot is deployed to Azure, the following checks must be completed before updating `url.txt`.

### Backend checks

* Open the deployed backend `/health` route.
* Confirm that the backend returns a successful status response.
* Confirm that the backend does not expose any secrets or debug information.
* Confirm that the Socket.IO endpoint is reachable by the frontend.

### Frontend checks

* Open the deployed public frontend URL in the browser.
* Confirm that the page loads over HTTPS.
* Confirm that the chat interface is visible.
* Confirm that the layout works on desktop and mobile screen sizes.

### Chatbot flow checks

* Send a normal message and confirm the bot replies once.
* Complete a restaurant order flow for several turns.
* Confirm that messages show timestamps.
* Test the soft fallback with an unclear message.
* Test reset and confirm the conversation starts again.
* Test export and confirm the JSON contains sender, text, and timestamp.

### Final submission check

* Update `url.txt` only after the deployed version works.
* Make sure `contributions.xlsx` is filled correctly.
* Make sure no generated folders or secrets are committed.
* Make sure the final version is merged normally into `main`.

## Final Local Verification

Behiry tested the latest project version locally before deployment preparation.

* Backend started successfully.
* The local `/health` endpoint worked.
* Frontend started successfully with Vite.
* The browser chatbot worked locally.
* User messages and bot replies appeared correctly.
* Reset cleared the current conversation and restarted the chat.
* Export downloaded a JSON file with sender, text, and timestamp.
* Message timestamps were visible in the chat.
* No duplicate bot replies were noticed during the local test.

Result: local acceptance is ready for deployment preparation.
