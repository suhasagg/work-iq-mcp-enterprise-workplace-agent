from typing import TypedDict,Any
from langgraph.graph import StateGraph,END
from app.orchestrator import supervisor
class State(TypedDict,total=False):
    request:str; principal:Any; approved:bool; result:dict
async def workplace_node(s):
    s["result"]=await supervisor.run(s["principal"],s["request"],s.get("approved",False));return s
builder=StateGraph(State);builder.add_node("workplace_supervisor",workplace_node)
builder.set_entry_point("workplace_supervisor");builder.add_edge("workplace_supervisor",END)
graph=builder.compile()
