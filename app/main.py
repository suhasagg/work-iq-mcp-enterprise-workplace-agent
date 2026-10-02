from fastapi import FastAPI,Depends,Query
from fastapi.responses import Response
from prometheus_client import Counter,generate_latest,CONTENT_TYPE_LATEST
from app.models import WorkplaceRequest
from app.security import principal
from app.orchestrator import supervisor
from app.memory import memory
from app.audit import audit
from app.workiq.discovery import discovery
RUNS=Counter("workplace_agent_runs_total","Workplace agent runs",["status"])
app=FastAPI(title="Work IQ MCP Enterprise Workplace Agent",version="1.0.0")
@app.get("/health/live")
async def live():return {"status":"ok"}
@app.post("/v1/run")
async def run(r:WorkplaceRequest,approved:bool=Query(False),p=Depends(principal)):
    x=await supervisor.run(p,r.request,approved);RUNS.labels(x["status"]).inc();return x
@app.get("/v1/discover")
async def discover(q:str,p=Depends(principal)):return await discovery.paths(q)
@app.get("/v1/schema")
async def schema(path:str,operation:str="fetch",p=Depends(principal)):return await discovery.schema(path,operation)
@app.get("/v1/memory")
async def mem(p=Depends(principal)):return memory.snapshot(p.tenant)
@app.get("/v1/audit")
async def aud(p=Depends(principal)):return [x for x in audit.events if x.get("tenant")==p.tenant or "tenant" not in x]
@app.get("/metrics")
async def metrics():return Response(generate_latest(),media_type=CONTENT_TYPE_LATEST)
