import asyncio
from dotenv import load_dotenv
import os

from langchain_core.messages import HumanMessage
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_groq import ChatGroq
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from mcp.client.stdio import stdio_client


load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

stdio_server_params = StdioServerParameters(
    command="python",
    args=["/home/yoga/courses/mcp-crash-course/servers/math_server.py"],
)


async def main():
    print("Hello from mcp-crash-course!")
    async with stdio_client(stdio_server_params) as (read, write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("Session initialized")
            tools = await load_mcp_tools(session)
            print("Tools loaded:", tools)
            
            agent = create_agent(llm, tools=tools)
            
            result = await agent.ainvoke({"messages":[HumanMessage(content="What is 54 + 2 * 3?")]})
            print("Agent result:", result["messages"][-1].content)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
