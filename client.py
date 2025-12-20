import asyncio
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
    }
}


async def main():
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()

    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool

    # print(named_tools)

    llm = ChatOpenAI(model="gpt-4.1", temperature=0.2)
    llm_with_tools = llm.bind_tools(tools)
    # print(type(llm_with_tools))

    prompt = "What is the remainder when 25 is divided by 21"
    result = await llm_with_tools.ainvoke(prompt)                   # Identify which tool to use
    
    if not getattr(result, "tool_calls", None):
        print("\n LLM Reply: ", result.content)
        return 
    
    # print(type(result))
    # print("Response: ", result.tool_calls[0]["name"])
    # print("Args: ", result.tool_calls[0]["args"]) 

    tool_name = result.tool_calls[0]["name"]
    tool_args = result.tool_calls[0]["args"]
    tool_id = result.tool_calls[0]["id"]
    tool_result = await named_tools[tool_name].ainvoke(tool_args)
    print("Tool Result: ", tool_result)

    tool_message = ToolMessage(content = tool_result, tool_name = tool_name, tool_call_id = tool_id)
    final_result = await llm_with_tools.ainvoke([prompt, result, tool_message])
    print("Final Response: ", final_result)




if __name__ == "__main__":
    asyncio.run(main())

