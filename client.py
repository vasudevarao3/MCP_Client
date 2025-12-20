import asyncio, json
from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, ToolMessage

load_dotenv()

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
    },
    "expense": {
        "transport": "streamable-http",
        "url": "https://expense-tracker-1812.fastmcp.app/mcp"
    },
    "manim-server":{
        "transport": "stdio",
        "command": "C:\\D\\Learnings\\Notes\\MCP_\\.venv\\Scripts\\python.exe",
        "args": [
            "C:\\D\\Learnings\\Notes\\MCP_\\manim-mcp-server\\src\\manim_server.py"
        ],
        "env": {
            "MANIM_EXECUTABLE": "C:\\D\\Learnings\\Notes\\MCP_\\.venv\\Scripts\\manim.exe"
        },
    }
}


async def main():
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()

    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool

    print("Available Tools: ", named_tools.keys())

    llm = ChatOpenAI(model="gpt-4.1", temperature=0.2)
    llm_with_tools = llm.bind_tools(tools)
    # print(type(llm_with_tools))

    prompt = "Draw a Triangle in place using the manim tool"
    result = await llm_with_tools.ainvoke(prompt)                   # Identify which tool to use
    
    if not getattr(result, "tool_calls", None):
        print("\n LLM Reply: ", result.content)
        return 
    
    # print(type(result))
    # print("Response: ", result.tool_calls[0]["name"])
    # print("Args: ", result.tool_calls[0]["args"]) 

    tool_messages = []
    for toll_call in result.tool_calls:
        tool_name = toll_call.get("name")
        tool_args = toll_call.get("args", {})
        tool_id = toll_call.get("id")

        print("Executing Tool: ", tool_name)
        print("With Args: ", tool_args)

        tool_result = await named_tools[tool_name].ainvoke(tool_args)
        print("Tool Result: ", tool_result)

        tool_message = ToolMessage(content = json.dumps(tool_result), tool_name = tool_name, tool_call_id = tool_id)
        tool_messages.append(tool_message)

    final_result = await llm_with_tools.ainvoke([prompt, result, *tool_messages])
    print("Final Response: ", final_result.content)




if __name__ == "__main__":
    asyncio.run(main())

