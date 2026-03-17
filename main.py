import os
from dotenv import load_dotenv
from smolagents import CodeAgent, LiteLLMModel
from smolagents.mcp_client import MCPClient

load_dotenv()

mcp_client = MCPClient(
    {
        "transport": "streamable-http",
        "url": os.environ.get("CIVIC_URL", "https://nexus.civic.com/hub/mcp"),
        "headers": {"Authorization": f"Bearer {os.environ['CIVIC_TOKEN']}"},
    }
)

tools = mcp_client.get_tools()
print(f"Loaded {len(tools)} tools from Civic")

model = LiteLLMModel(model_id="anthropic/claude-sonnet-4-6")
agent = CodeAgent(tools=tools, model=model)

result = agent.run("What tools do you have? List the categories briefly.")
print(result)

mcp_client.disconnect()
