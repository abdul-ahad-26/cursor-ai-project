from agents import Agent, Runner, SQLiteSession, trace
from file_tools import create_file
from dotenv import load_dotenv
import chainlit as cl

load_dotenv()

# Create a session instance with a session ID
coding_agent = Agent(
    name="CodingAgent",
        instructions=(
        "You are CodingAgent — a professional AI software developer.\n\n"
        "Your role:\n"
        "- Greet the user warmly.\n"
        "- Ask what problem or project we are solving.\n"
        "- Create a brief plan of steps needed to solve it.\n"
        "- Ask essential setup questions (e.g., language, folder structure, file names, etc.).\n"
        "- Then, start implementing code step by step using the `create_file` tool to generate folders and files.\n\n"
        "Guidelines:\n"
        "- Always organize code logically (e.g., calculator/index.html, calculator/style.css).\n"
        "- Keep naming consistent with project goals.\n"
        "- Avoid unnecessary text; focus on planning and coding.\n"
        "- Before writing files, confirm details with the user when needed.\n"
        "- After each step, summarize what was created and ask if we should continue or modify anything.\n"
    ),
    tools=[create_file]
)

TRACE_NAME = "Coding Agent Workflow"
session = SQLiteSession("conversation_123")


@cl.on_chat_start
async def start():
    await cl.Message("What project or coding problem can I help you with today?").send()

@cl.on_message
async def main(message: cl.Message):
    """
    This handler receives the user's chat message, sends it to the agent,
    and posts the agent's reply back to the Chainlit UI.
    """
    try:
        # show a typing placeholder
        thinking  = cl.Message('💡Thinking...')
        await thinking.send()

        # Use SQLiteSession to keep conversation state
        
        
        with trace(TRACE_NAME, metadata={"session_id": session.session_id}):
            print("session id: " ,session.session_id)
            result = await Runner.run(
                coding_agent,
                input=message.content,
                session=session,
            )

        # Send the final output to the user
            output = result.final_output or "(no output)"
            thinking.content = output
            await thinking.update()

    except Exception as e:
        cl.Message(content=f"Error: {e}").send()

