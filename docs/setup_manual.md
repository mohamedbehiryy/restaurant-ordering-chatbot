# Setup Manual

This manual explains how to run the chatbot project locally.

## Requirements

The project needs:

* Git
* Python 3
* Node.js and npm
* PowerShell or another terminal
* A modern browser

## 1. Backend setup

Open a terminal in the project folder and run:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Keep the backend terminal running.

## 2. Frontend setup

Open a second terminal in the project folder and run:

```powershell
cd frontend
npm install
npm run dev
```

Open the local frontend URL shown in the terminal, for example:

```text
http://localhost:5173/
```

For local development, the frontend connects to `http://localhost:5000` by default. For deployment, set `VITE_BACKEND_URL` to the public backend URL before building or serving the frontend.

## 3. Local test

After backend and frontend are running:

1. Send a message to the chatbot.
2. Check that the bot replies once.
3. Test the reset button.
4. Test the export button.
5. Check that the exported JSON contains sender, text, and timestamp.

## 4. Notes

* Backend and frontend must run at the same time.
* Use two terminals: one for backend and one for frontend.
* Deployment should only happen after the local version works.
* Do not commit generated folders such as node_modules, .venv, dist, or build.
* Do not commit .env files, secrets, API keys, or Azure credentials.
