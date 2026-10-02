import pytest
from app.workiq.client import workiq,TEN_TOOLS
@pytest.mark.asyncio
async def test_all_tools_known():
    assert len(TEN_TOOLS)==10
    x=await workiq.call("search_paths",{"filter":"messages"})
    assert "structuredContent" in x
