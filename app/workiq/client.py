import uuid,httpx
from app.config import settings
try:
    from azure.identity.aio import DefaultAzureCredential
except Exception:
    DefaultAzureCredential=None

TEN_TOOLS={"fetch","create_entity","update_entity","delete_entity","do_action","call_function",
           "ask","list_agents","get_schema","search_paths"}

class WorkIQClient:
    """Remote Work IQ MCP JSON-RPC client with deterministic local development mode."""
    def __init__(self): self.endpoint=settings.workiq_mcp_endpoint
    async def _headers(self):
        h={"content-type":"application/json","accept":"application/json, text/event-stream"}
        if self.endpoint and DefaultAzureCredential and settings.workiq_token_scope:
            cred=DefaultAzureCredential()
            try:
                tok=await cred.get_token(settings.workiq_token_scope)
                h["authorization"]="Bearer "+tok.token
            finally: await cred.close()
        return h
    async def call(self,name:str,args:dict):
        if name not in TEN_TOOLS: raise ValueError("unsupported Work IQ MCP tool")
        if not self.endpoint:
            return self._fixture(name,args)
        payload={"jsonrpc":"2.0","id":str(uuid.uuid4()),"method":"tools/call",
                 "params":{"name":name,"arguments":args}}
        async with httpx.AsyncClient(timeout=settings.tool_timeout_seconds,follow_redirects=False) as c:
            r=await c.post(self.endpoint,headers=await self._headers(),json=payload)
            r.raise_for_status()
            return r.json()
    def _fixture(self,name,args):
        if name=="search_paths":
            f=str(args.get("filter",""))
            paths=[]
            catalog=["/me/messages","/me/events","/me/chats/{id}/messages","/me/drive/root/children",
                     "/users/{id}","/sites/{id}","/me/sendMail"]
            for p in catalog:
                if not f or f.lower().replace(".*","") in p.lower():
                    paths.append({"path":p,"operations":["fetch","create","update"]})
            return {"structuredContent":{"paths":paths},"local":True}
        if name=="get_schema":
            return {"text":{"type":"object","properties":{}},"local":True,"request":args}
        if name=="ask":
            return {"answer":"Local Work IQ Copilot reasoning fixture.","local":True,"request":args}
        if name=="list_agents":
            return {"agents":[],"local":True}
        return {"results":[{"data":{"fixture":True,"tool":name,"arguments":args},"statusCode":200}],"local":True}
workiq=WorkIQClient()
