import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient


SERVERS = {
    "math": {
        "transport": "stdio",
        "command": "C:\\Users\\konda\\AppData\\Local\\Programs\\Python\\Python314\\Scripts\\uv.exe",
        "args": [
            "run",
            "fastmcp",
            "run",
            "C:\\D\\Just_Go\\mcp_client\\main.py"
        ]
    }
}


async def main():
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()
    
    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool

    print(named_tools)



if __name__ == "__main__":
    asyncio.run(main())

