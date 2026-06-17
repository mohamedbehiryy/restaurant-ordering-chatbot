# Backend Startup Guide

## Local startup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Verify it works by opening: http://localhost:5000/health

Expected response:
```json
{"status": "ok", "active_sessions": 0}
```

## Environment variables

| Variable | Default | Description |
|---|---|---|
| PORT | 5000 | Port the backend listens on. Azure sets this automatically. |
| FLASK_DEBUG | false | Set to `true` locally for debug mode. Never enable on Azure. |

## Azure startup assumption

Azure App Service sets the `PORT` environment variable automatically.
The backend reads it with `os.environ.get("PORT", 5000)` so no manual config is needed.

The backend binds to `host="0.0.0.0"` which is required for Azure to route traffic in.

Assumed Azure startup command:
```
python app.py
```

Set this in: Azure Portal > App Service > Configuration > General settings > Startup Command.

## Post-startup verification

After starting (locally or on Azure), check these in order:

1. `GET /health` returns `{"status": "ok", "active_sessions": 0}`
2. Frontend can connect via Socket.IO
3. Send a message — bot replies with `sender`, `text`, `timestamp`
4. Reset works — one welcome message returned
5. Export works — JSON with `messages` and `message_count`
