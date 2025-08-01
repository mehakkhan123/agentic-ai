from dotenv import load_dotenv
import os
from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig, Runner

load_dotenv()
openrouter_api_key=os.getenv("OPENROUTER_API_KEY")

if not openrouter_api_key:
    raise ValueError("openrouter api key is not set")

external_client = AsyncOpenAI(
    api_key=openrouter_api_key,
    base_url="https://openrouter.ai/api/v1",
)

#Initialize model
model= OpenAIChatCompletionsModel(
    model="google/gemini-2.0-flash-exp:free",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant. Write something that I ask for."
)

response = Runner.run_sync(
    agent,
    input="Write an essay on Quaid e Azam",
    run_config=config
)

print(response)