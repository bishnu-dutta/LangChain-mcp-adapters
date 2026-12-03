from langchain_core.messages import HumanMessage
from google.genai._gaos.models import createagent
import asyncio
import sys
import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", thinking_level="minimal")

stdio_server_params = StdioServerParameters(
    command=sys.executable,
    args=["D:/LangChain & LangGraph/mcp-servers/langChain-mcp/servers/math_server.py"],
)


async def main():
    async with (
        stdio_client(stdio_server_params) as (read, write),
        ClientSession(read_stream=read, write_stream=write) as session,
    ):
        await session.initialize()
        # tools = await session.list_tools() MCP class
        tools = await load_mcp_tools(session)
        # print(tools)
        agent = create_agent(llm, tools)

        result = await agent.ainvoke(
            {"messages": [HumanMessage(content="What is 6+7x55?")]}
        )
        print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
