import asyncio,uuid
from app.planner import planner
from app.agents import AGENTS
from app.memory import memory
class Supervisor:
    async def run(self,p,request,approved=False):
        run_id=str(uuid.uuid4());plan=planner.compile(request)
        results={};evidence=[];pending={t.id:t for t in plan.tasks}
        memory.event(p.tenant,"working",run_id,{"goal":request,"plan":plan.model_dump()})
        while pending:
            ready=[t for t in pending.values() if all(d in results for d in t.dependencies)]
            if not ready:raise RuntimeError("DAG deadlock")
            async def one(t):
                c={"run_id":run_id,"results":results,"evidence":evidence,"approved":approved}
                return t,await AGENTS[t.agent].run(p,t,c)
            for t,r in await asyncio.gather(*(one(t) for t in ready)):
                results[t.id]=r.model_dump();evidence.extend(r.evidence);pending.pop(t.id)
                memory.event(p.tenant,"episodic",f"{run_id}:{t.id}",r.model_dump())
                if r.status=="approval_required":
                    return {"run_id":run_id,"status":"approval_required","plan":plan.model_dump(),"results":results}
        verification=results.get("verify",{}).get("output",{})
        answer=f"Workplace workflow completed. verified={verification.get('verified',False)}"
        memory.event(p.tenant,"conversation",run_id,{"request":request,"answer":answer})
        memory.event(p.tenant,"semantic",run_id,{"summary":answer})
        return {"run_id":run_id,"status":"succeeded","answer":answer,"plan":plan.model_dump(),
                "results":results,"evidence":evidence,"verification":verification}
supervisor=Supervisor()
