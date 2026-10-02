import time
class SchemaCache:
    def __init__(self,ttl=900): self.ttl=ttl; self.data={}
    def get(self,k):
        x=self.data.get(k)
        if not x or x[0]<time.time(): return None
        return x[1]
    def put(self,k,v): self.data[k]=(time.time()+self.ttl,v)
schema_cache=SchemaCache()
