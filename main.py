# Loyiha: FastAPI WebSocket Real-Time Guruh Chat Ilovasi
# Muallif: To‘liyev Bunyod Bekbergan o‘g‘li (1004-guruh, 10-sinf)

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse

app = FastAPI(title="FastAPI Real-Time Chat")

class ConnectionManager:
    def __init__(self):
        self.active: list[WebSocket] = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.active.append(ws)

    def disconnect(self, ws: WebSocket):
        if ws in self.active:
            self.active.remove(ws)

    async def broadcast(self, message: str):
        for ws in list(self.active):
            await ws.send_text(message)

manager = ConnectionManager()

@app.get("/")
def chat_page():
    return HTMLResponse("""<!DOCTYPE html><html><body style='font-family:sans-serif;max-width:520px;margin:30px auto'>
    <h2>FastAPI WebSocket Chat</h2>
    <div id='log' style='border:1px solid #ccc;height:220px;overflow:auto;padding:8px;margin-bottom:8px'></div>
    <input id='msg' placeholder='Xabar yozing...' style='width:75%;padding:6px'/>
    <button onclick='send()'>Yuborish</button>
    <script>
      const ws = new WebSocket((location.protocol==='https:'?'wss://':'ws://')+location.host+'/ws/chat');
      ws.onmessage = e => { log.innerHTML += '<div>'+e.data+'</div>'; };
      function send(){ if(msg.value){ ws.send(msg.value); msg.value=''; } }
    </script></body></html>""")

@app.websocket("/ws/chat")
async def websocket_endpoint(ws: WebSocket):
    await manager.connect(ws)
    try:
        while True:
            data = await ws.receive_text()
            await manager.broadcast(data)
    except WebSocketDisconnect:
        manager.disconnect(ws)
