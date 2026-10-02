from typing import Any,Literal
from pydantic import BaseModel,Field
class WorkplaceRequest(BaseModel):
    request:str
    session_id:str|None=None
    context:dict[str,Any]=Field(default_factory=dict)
class Task(BaseModel):
    id:str
    agent:Literal["email","meeting","file","calendar","teams","people","copilot","verifier"]
    instruction:str
    dependencies:list[str]=Field(default_factory=list)
    operation:Literal["read","create","update","delete","action","reason"]="read"
class Plan(BaseModel):
    goal:str
    tasks:list[Task]
class ToolCall(BaseModel):
    name:Literal["fetch","create_entity","update_entity","delete_entity","do_action","call_function","ask","list_agents","get_schema","search_paths"]
    arguments:dict[str,Any]=Field(default_factory=dict)
class AgentResult(BaseModel):
    task_id:str
    agent:str
    status:Literal["ok","failed","denied","approval_required"]
    output:Any=None
    evidence:list[dict[str,Any]]=Field(default_factory=list)
    error:str|None=None
