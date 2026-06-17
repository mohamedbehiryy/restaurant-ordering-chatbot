# Backend Deployment Notes

Written by Youssef (backend owner) for Behiry (deployment owner).

## Flask development warning

When running `python app.py` locally, Flask prints:

```
WARNING: This is a development server. Do not use it in a production deployment.
```

This is normal and expected locally. It does not affect functionality during development or demo.

## Port configuration

The backend reads the port from the `PORT` environment variable:

```python
port = int(os.environ.get("PORT", 5000))
```

- Locally: defaults to port 5000
- On Azure: Azure App Service sets `PORT` automatically — no manual config needed

## Host binding

The backend binds to `host="0.0.0.0"` which means it accepts connections from all interfaces. This is required for Azure to route external traffic to the app. Without this, only localhost connections would be accepted.

## Azure startup command

Set this in Azure Portal under App Service > Configuration > General settings > Startup Command:

```
python app.py
```

## Environment variables to set on Azure

| Variable | Value on Azure | Notes |
|---|---|---|
| PORT | Set automatically by Azure | Do not override |
| FLASK_DEBUG | false | Never enable debug on production |

## CORS configuration

The backend allows all origins:

```python
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")
```

This allows the frontend to connect from any URL. On Azure this is required because the frontend and backend may be on different domains.

## Socket.IO over HTTPS

Socket.IO must be tested specifically over HTTPS after deployment — not just HTTP. The WebSocket upgrade behaves differently on HTTPS and may fail if the Azure configuration does not support WebSocket connections.

**To enable WebSocket on Azure App Service:**
Go to Azure Portal > App Service > Configuration > General settings > Web sockets > On

Without this setting enabled, Socket.IO will fall back to polling which may cause issues.

## Health route

After deployment, verify the backend is running:

```
GET https://<your-azure-url>/health
```

Expected response:
```json
{"status": "ok", "active_sessions": 0}
```

## Socket.IO events reference

| Event | Direction | Payload |
|---|---|---|
| `user_message` | frontend → backend | `{ "text": "..." }` |
| `bot_message` | backend → frontend | `{ "sender", "text", "timestamp", "state", "order" }` |
| `reset` | frontend → backend | none |
| `export` | frontend → backend | none |
| `export_data` | backend → frontend | `{ "messages": [...], "message_count": N }` |
