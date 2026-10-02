from app.policy import policy
from app.audit import audit
from app.workiq.client import workiq
class GovernanceGateway:
    async def call(self,p,tool,args,run_id,approved=False):
        decision,reason=policy.decide(p,tool,args,approved)
        audit.append({"run_id":run_id,"tenant":p.tenant,"subject":p.subject,"tool":tool,
                      "decision":decision,"reason":reason})
        if decision!="allow":return {"status":decision,"reason":reason}
        try:
            result=await workiq.call(tool,args)
            audit.append({"run_id":run_id,"tool":tool,"outcome":"success"})
            return {"status":"ok","result":result}
        except Exception as e:
            audit.append({"run_id":run_id,"tool":tool,"outcome":"failure","error":type(e).__name__})
            return {"status":"failed","reason":str(e)}
gateway=GovernanceGateway()
