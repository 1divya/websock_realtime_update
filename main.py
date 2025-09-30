from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import asyncio

app = FastAPI(title="Realtime Active Users")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Global state (for demo only; in production use Redis or DB)
active_connections = set()


async def broadcast_count():
    count = len(active_connections)
    for ws in list(active_connections):
        try:
            await ws.send_json({"active_users": count})
        except Exception:
            # drop broken connection
            try:
                active_connections.remove(ws)
            except KeyError:
                pass


@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    active_connections.add(ws)
    await broadcast_count()
    try:
        while True:
            await ws.receive_text()  # keep alive, ignore content
    except WebSocketDisconnect:
        active_connections.remove(ws)
        await broadcast_count()
    except Exception:
        try:
            active_connections.remove(ws)
        except KeyError:
            pass
        await broadcast_count()


@app.get("/")
async def index():
    return HTMLResponse("""<h2>Visit <a href='/static/client.html'>Client</a></h2>""")