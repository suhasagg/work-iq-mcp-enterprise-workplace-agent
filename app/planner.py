from app.models import Plan,Task
class Planner:
    def compile(self,goal):
        q=goal.lower(); tasks=[]
        def add(id,agent,instruction,op="read",deps=None):
            if not any(t.id==id for t in tasks):
                tasks.append(Task(id=id,agent=agent,instruction=instruction,operation=op,dependencies=deps or []))
        if any(x in q for x in ["email","mail","inbox","outlook","send"]):add("email","email",goal,"action" if "send" in q else "read")
        if any(x in q for x in ["meeting","transcript","meeting notes"]):add("meeting","meeting",goal)
        if any(x in q for x in ["file","document","sharepoint","onedrive","presentation"]):add("file","file",goal)
        if any(x in q for x in ["calendar","schedule","event","availability"]):add("calendar","calendar",goal,"create" if any(x in q for x in ["create","schedule","book"]) else "read")
        if any(x in q for x in ["teams","chat","channel","message"]):add("teams","teams",goal)
        if any(x in q for x in ["person","people","colleague","manager","who "]):add("people","people",goal)
        if not tasks:add("copilot","copilot",goal,"reason")
        deps=[t.id for t in tasks]
        add("verify","verifier","Verify evidence and policy outcomes","read",deps)
        return Plan(goal=goal,tasks=tasks)
planner=Planner()
