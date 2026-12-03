import asyncio
import os

from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", thinking_level="minimal")

stdio_server_params = StdioServerParameters(
    command="python",
    args=["D:/LangChain & LangGraph/mcp-servers/langChain-mcp/math_server.py"],
)


async def main():
    print("Hello from langchain-mcp!")


if __name__ == "__main__":
    asyncio.run(main())
