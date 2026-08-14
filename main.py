import asyncio
from dotenv import load_dotenv
import os

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_groq import ChatGroq
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from mcp.client.stdio import stdio_client


load_dotenv()

llm = ChatGroq(model="llama-2-13b-chat", temperature=0)

stdio_server_params = StdioServerParameters(
    command="python",
    args=["/home/yoga/courses/mcp-crash-course/servers/math_server.py"],
)


async def main():
    print("Hello from mcp-crash-course!")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
