import asyncio
import json
import os

from dotenv import load_dotenv
from groq import Groq

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


load_dotenv()

groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


async def main():

    server_params = StdioServerParameters(
        command="uv",
        args=["run", "python", "server.py"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # Get tools from MCP server
            mcp_tools = await session.list_tools()

            print("\nConnected to MCP Server")

            for tool in mcp_tools.tools:
                print("MCP Tool:", tool.name)

            # Convert MCP tools into Groq tool format
            groq_tools = []

            for tool in mcp_tools.tools:

                groq_tools.append(
                    {
                        "type": "function",
                        "function": {
                            "name": tool.name,
                            "description": tool.description or "",
                            "parameters": tool.input_schema
                        }
                    }
                )

            print("\nAI Student Assistant started.")
            print("Type 'exit' to stop.")

            while True:

                user_input = input("\nYou: ")

                if user_input.lower() == "exit":
                    print("Assistant: Goodbye!")
                    break

                messages = [
                    {
                        "role": "system",
                        "content": (
                            "You are a student assistant. "
                            "Use the available tools whenever the user asks "
                            "for student information. "
                            "Do not invent student details."
                        )
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]

                # First LLM call
                response = groq_client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=messages,
                    tools=groq_tools,
                    tool_choice="auto"
                )

                assistant_message = response.choices[0].message

                # Check whether LLM wants to call a tool
                if assistant_message.tool_calls:

                    messages.append(assistant_message)

                    for tool_call in assistant_message.tool_calls:

                        tool_name = tool_call.function.name

                        arguments = json.loads(
                            tool_call.function.arguments
                        )

                        print(
                            f"\n[LLM selected tool: {tool_name}]"
                        )

                        print(
                            f"[Arguments: {arguments}]"
                        )

                        # Call MCP tool
                        result = await session.call_tool(
                            tool_name,
                            arguments=arguments
                        )

                        tool_result = result.content[0].text

                        print(
                            f"[MCP result: {tool_result}]"
                        )

                        # Give tool result back to LLM
                        messages.append(
                            {
                                "role": "tool",
                                "tool_call_id": tool_call.id,
                                "content": tool_result
                            }
                        )

                    # Second LLM call
                    final_response = groq_client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=messages,
                        tools=groq_tools
                    )

                    print(
                        "\nAssistant:",
                        final_response.choices[0].message.content
                    )

                else:

                    print(
                        "\nAssistant:",
                        assistant_message.content
                    )


if __name__ == "__main__":
    asyncio.run(main())