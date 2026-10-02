from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
    env:str="dev"
    workiq_mcp_endpoint:str=""
    workiq_token_scope:str=""
    redis_url:str="redis://localhost:6379/0"
    database_url:str="postgresql+asyncpg://workiq:workiq@localhost:5432/workiq"
    jwt_secret:str="change-me"
    approval_secret:str="change-me"
    max_parallel_agents:int=6
    tool_timeout_seconds:float=30
    max_tool_calls_per_run:int=40
    model_config=SettingsConfigDict(env_file=".env",extra="ignore")
settings=Settings()
