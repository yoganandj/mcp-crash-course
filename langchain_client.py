from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
import asyncio
from dotenv import load_dotenv


load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

async def main():
    print("Hello Langchain MCP Client!")
    
    
if __name__ == "__main__":
    asyncio.run(main())    