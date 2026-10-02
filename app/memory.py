from collections import defaultdict,deque
import time
class WorkplaceMemory:
    def __init__(self):
        self.working=defaultdict(dict);self.conversation=defaultdict(lambda:deque(maxlen=50))
        self.episodic=defaultdict(list);self.semantic=defaultdict(list);self.entity=defaultdict(dict)
    def event(self,tenant,layer,key,value):
        r={"key":key,"value":value,"ts":time.time()}
        x=getattr(self,layer)
        if isinstance(x[tenant],dict):x[tenant][key]=r
        else:x[tenant].append(r)
    def snapshot(self,t):
        return {k:(list(getattr(self,k)[t].values()) if isinstance(getattr(self,k)[t],dict) else list(getattr(self,k)[t]))
                for k in ["working","conversation","episodic","semantic","entity"]}
memory=WorkplaceMemory()
