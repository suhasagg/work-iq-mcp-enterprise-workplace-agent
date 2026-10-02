import re
BLOCKED_SEGMENTS=("/authentication/","/servicePrincipals/")
READ_TOOLS={"fetch","call_function","ask","list_agents","get_schema","search_paths"}
WRITE_TOOLS={"create_entity","update_entity","delete_entity","do_action"}
class PolicyEngine:
    def decide(self,p,tool,args,approved=False):
        path=str(args.get("entityUrl") or args.get("entityUrls") or args.get("path") or "")
        if any(x.lower() in path.lower() for x in BLOCKED_SEGMENTS):
            return "deny","blocked resource segment"
        if tool in READ_TOOLS:
            return ("allow","read allowed") if "workiq:read" in p.scopes else ("deny","missing read scope")
        if tool in WRITE_TOOLS:
            if "workiq:write" not in p.scopes:return "deny","missing write scope"
            if not approved:return "approval_required","mutation requires explicit approval"
            return "allow","approved mutation"
        return "deny","unknown capability"
policy=PolicyEngine()
