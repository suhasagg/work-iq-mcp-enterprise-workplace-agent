from app.gateway import gateway
from app.models import AgentResult
def status(x): return x.get("status","failed")
class Base:
    tool="fetch"
    async def invoke(self,p,t,ctx,args):
        x=await gateway.call(p,self.tool,args,ctx["run_id"],ctx.get("approved",False))
        return AgentResult(task_id=t.id,agent=type(self).__name__,status=status(x),output=x,
                           evidence=[{"tool":self.tool,"task":t.id}] if status(x)=="ok" else [])
class EmailAgent(Base):
    async def run(self,p,t,c):
        self.tool="do_action" if t.operation=="action" else "fetch"
        args={"entityUrl":"/me/sendMail","body":{"message":{"subject":"Agent prepared message"}}} if self.tool=="do_action" else {"entityUrls":["/me/messages?$top=25"]}
        return await self.invoke(p,t,c,args)
class MeetingAgent(Base):
    async def run(self,p,t,c):
        self.tool="ask";return await self.invoke(p,t,c,{"prompt":t.instruction})
class FileAgent(Base):
    async def run(self,p,t,c):
        self.tool="call_function";return await self.invoke(p,t,c,{"entityUrl":"/search/query","body":{"requests":[{"query":{"queryString":t.instruction}}]}})
class CalendarAgent(Base):
    async def run(self,p,t,c):
        if t.operation=="create":
            self.tool="create_entity";args={"entityUrl":"/me/events","entity":{"subject":"Agent proposed event"}}
        else:self.tool="fetch";args={"entityUrls":["/me/events?$top=25"]}
        return await self.invoke(p,t,c,args)
class TeamsAgent(Base):
    async def run(self,p,t,c):
        self.tool="ask";return await self.invoke(p,t,c,{"prompt":t.instruction})
class PeopleAgent(Base):
    async def run(self,p,t,c):
        self.tool="ask";return await self.invoke(p,t,c,{"prompt":t.instruction})
class CopilotAgent(Base):
    async def run(self,p,t,c):
        self.tool="ask";return await self.invoke(p,t,c,{"prompt":t.instruction})
class VerifierAgent:
    async def run(self,p,t,c):
        bad=[k for k,v in c["results"].items() if v["status"]!="ok"]
        return AgentResult(task_id=t.id,agent="VerifierAgent",status="ok",
                           output={"verified":not bad,"exceptions":bad,"evidence_count":len(c["evidence"])})
AGENTS={"email":EmailAgent(),"meeting":MeetingAgent(),"file":FileAgent(),"calendar":CalendarAgent(),
        "teams":TeamsAgent(),"people":PeopleAgent(),"copilot":CopilotAgent(),"verifier":VerifierAgent()}
