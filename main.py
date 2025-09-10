from agents import Agent, Runner,OpenAIChatCompletionsModel, RunConfig 

from openai.types.responses import ResponseTextDeltaEvent
import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
import chainlit as cl


load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")


client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"

)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client

)

config = RunConfig(
    model=model,
    model_provider=client,
    tracing_disabled=True


)


agent_general = Agent(
    name="general assistant",
    instructions=""" 
   - You are a helpful assistant that can answer any question.
   - You can answer questions about any topic.
   - you can give the answer at all topics you can.
   """

)

@cl.on_chat_start
async def start():
   cl.user_session.set("history", [])
   await cl.Message(content="Hello! How can I help you today?").send()


@cl.on_message
async def main(message: cl.Message):

    history = cl.user_session.get("history")
    history.append({"role": "user", "content": message.content})   

    msg = cl.Message(content="")
    await msg.send()

    result = Runner.run_streamed(
        agent_general,
        input = history,
        run_config=config

    )
    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            await msg.stream_token(event.data.delta)

    history.append({"role": "assistant", "content": result.final_output})
    cl.user_session.set("history", history)
    await cl.Message(content=result.final_output).send()
