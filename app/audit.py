import time,hashlib,json
class AuditLog:
    def __init__(self):self.events=[]
    def append(self,event):
        prior=self.events[-1]["hash"] if self.events else "GENESIS"
        body={"ts":time.time(),**event,"prior":prior}
        body["hash"]=hashlib.sha256(json.dumps(body,sort_keys=True,default=str).encode()).hexdigest()
        self.events.append(body);return body
audit=AuditLog()
