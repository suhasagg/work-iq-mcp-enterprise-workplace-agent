from app.workiq.client import workiq
from app.workiq.schema_cache import schema_cache
class SchemaDiscovery:
    async def paths(self,query):
        return await workiq.call("search_paths",{"filter":query})
    async def schema(self,path,operation):
        key=f"{operation}:{path}"
        cached=schema_cache.get(key)
        if cached:return cached
        v=await workiq.call("get_schema",{"path":path,"operationType":operation,"format":"jsonschema"})
        schema_cache.put(key,v);return v
discovery=SchemaDiscovery()
