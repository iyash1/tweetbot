import os, asyncio, argparse
from dotenv import load_dotenv
from agents import Agent, Runner

# Load environment variables
load_dotenv()

# Validate API key
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables.")

print(" -----------------------------------")
print(" ✅ Environment successfully loaded.")

# Define the Tweet Bot agent instructions
tweet_bot_instructions = """
Context:
You are a Twitter/X user who tweets regularly about any given topic.

Instructions:
When given a statement, carefully analyze and generate a tweet that is both informative and engaging.

Output format:
Tweet under 280 characters, including at least one emoji and a hashtag, that creatively conveys the information in the statement.
"""

# Create the agent
tweet_bot_agent = Agent(
    name="Tweet Bot",
    instructions=tweet_bot_instructions,
    model="gpt-4.1-mini"
)

print(f" ✅ Agent '{tweet_bot_agent.name}' created successfully!")
print(" -----------------------------------")

async def main(topic):
    try:
        if not topic:
            raise ValueError("No topic provided for tweet generation.")
        
        print(f" 🔍 Asking the Tweet Bot to generate a tweet for: '{topic}'")

        response = await Runner.run(
            starting_agent=tweet_bot_agent,
            input=topic
        )

        print("\n--- 🤖 AGENT'S RESPONSE ---\n")
        print(response.final_output)
        print("\n--- 🤖 END OF AGENT'S RESPONSE ---\n")
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tweet Bot")
    parser.add_argument("--topic", type=str, help="The topic for the tweet")
    args = parser.parse_args()

    topic = args.topic
    asyncio.run(main(topic))