# Loyiha: FastAPI WebSocket Real-Time Guruh Chat Platformasi
# Muallif: To‘liyev Bunyod Bekbergan o‘g‘li (1004-guruh, 10-sinf)

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from datetime import datetime
from app.config import APP_NAME, APP_AUTHOR

app = FastAPI(title=APP_NAME, version="2.0.0")

class RoomManager:
    def __init__(self):
        self.rooms: dict[str, list[WebSocket]] = {}
        self.history: dict[str, list[dict]] = {}

    async def join(self, room: str, ws: WebSocket):
        await ws.accept()
        self.rooms.setdefault(room, []).append(ws)
        for msg in self.history.get(room, [])[-20:]:
            await ws.send_json(msg)

    def leave(self, room: str, ws: WebSocket):
        if room in self.rooms and ws in self.rooms[room]:
            self.rooms[room].remove(ws)

    async def broadcast(self, room: str, user: str, text: str):
        payload = {"user": user, "text": text, "time": datetime.now().strftime("%H:%M:%S")}
        self.history.setdefault(room, []).append(payload)
        for ws in list(self.rooms.get(room, [])):
            await ws.send_json(payload)

manager = RoomManager()

@app.get("/", response_class=HTMLResponse)
def index():
    return f"""<!DOCTYPE html><html lang='uz'><head><meta charset='UTF-8'><title>{APP_NAME}</title></head>
    <body style='font-family:system-ui;background:#0f172a;color:#f8fafc;padding:24px'>
    <div style='max-width:600px;margin:0 auto;background:#1e293b;padding:20px;border-radius:14px'>
      <h2>💬 {APP_NAME}</h2><small>Muallif: {APP_AUTHOR}</small>
      <div id='log' style='height:260px;overflow:auto;background:#0f172a;padding:10px;border-radius:8px;margin:12px 0'></div>
      <input id='usr' value='Talaba' style='width:22%;padding:8px'/>
      <input id='txt' placeholder='Xabar...' style='width:55%;padding:8px'/>
      <button onclick='send()' style='padding:8px 14px;background:#4f46e5;color:#fff;border:none;border-radius:6px'>Yuborish</button>
    </div>
    <script>
      const ws = new WebSocket((location.protocol==='https:'?'wss://':'ws://')+location.host+'/ws/1004');
      ws.onmessage = e => {{ const m = JSON.parse(e.data); log.innerHTML += `<div><b>${{m.user}}</b> <small>[${{m.time}}]</small>: ${{m.text}}</div>`; }};
      function send(){{ if(txt.value){{ ws.send(JSON.stringify({{user:usr.value,text:txt.value}})); txt.value=''; }} }}
    </script></body></html>"""

@app.websocket("/ws/{room}")
async def ws_room(ws: WebSocket, room: str):
    await manager.join(room, ws)
    try:
        while True:
            data = await ws.receive_json()
            await manager.broadcast(room, str(data.get("user", "Mehmon")), str(data.get("text", "")))
    except WebSocketDisconnect:
        manager.leave(room, ws)
