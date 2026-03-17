import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from smolagents import CodeAgent, LiteLLMModel
from smolagents.mcp_client import MCPClient

load_dotenv()

CIVIC_URL = os.environ.get("CIVIC_URL", "https://nexus.civic.com/hub/mcp")
CIVIC_TOKEN = os.environ["CIVIC_TOKEN"]

mcp_client = MCPClient({
    "transport": "streamable-http",
    "url": CIVIC_URL,
    "headers": {"Authorization": f"Bearer {CIVIC_TOKEN}"},
})
tools = mcp_client.get_tools()
model = LiteLLMModel(model_id="anthropic/claude-sonnet-4-6")
agent = CodeAgent(tools=tools, model=model)

app = FastAPI()

HTML = """<!DOCTYPE html><html><head><title>Smolagents + Civic</title><style>body{font-family:system-ui;max-width:800px;margin:40px auto;padding:0 20px;background:#f5f5f5}#chat{background:white;border-radius:8px;padding:20px;min-height:400px;margin-bottom:16px;overflow-y:auto}.msg{margin:8px 0;padding:8px 12px;border-radius:6px}.user{background:#e3f2fd;text-align:right}.assistant{background:#f3e5f5}#input-row{display:flex;gap:8px}#input{flex:1;padding:10px;border:1px solid #ddd;border-radius:6px;font-size:14px}button{padding:10px 20px;background:#6366f1;color:white;border:none;border-radius:6px;cursor:pointer}</style></head><body><h2>Smolagents + Civic MCP Hub</h2><div id="chat"></div><div id="input-row"><input id="input" placeholder="Ask something..." onkeydown="if(event.key==='Enter')send()"><button onclick="send()">Send</button></div><script>async function send(){const i=document.getElementById('input'),c=document.getElementById('chat'),m=i.value.trim();if(!m)return;i.value='';c.innerHTML+=`<div class="msg user">${m}</div>`;const r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:m})});const d=await r.json();c.innerHTML+=`<div class="msg assistant">${d.response}</div>`;c.scrollTop=c.scrollHeight;}</script></body></html>"""

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: ChatRequest):
    result = agent.run(req.message)
    return {"response": str(result)}

@app.get("/")
async def root():
    return HTMLResponse(HTML)
