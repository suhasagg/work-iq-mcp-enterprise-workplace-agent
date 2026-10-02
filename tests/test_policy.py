from app.policy import policy
from app.security import Principal
p=Principal("u","t",frozenset({"workiq:read","workiq:write"}))
def test_read_allowed(): assert policy.decide(p,"fetch",{"entityUrls":["/me/messages"]})[0]=="allow"
def test_write_needs_approval(): assert policy.decide(p,"do_action",{"entityUrl":"/me/sendMail"})[0]=="approval_required"
def test_blocked_path(): assert policy.decide(p,"fetch",{"entityUrls":["/servicePrincipals/"]})[0]=="deny"
