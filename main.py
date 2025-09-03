from dotenv import load_dotenv
import os
import argparse

from langchain.agents import create_react_agent, AgentExecutor
from langchain_openai import ChatOpenAI

from utils.tools import tools
from utils.prompt import prompt

# Load environment variables from .env file
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


def run_questions(questions):
    for question in questions:
        print(f"\n===== Testing: {question} =====")
        result = agent_executor.invoke({"input": question})
        print(f"Final Answer: {result['output']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ask the agent one or more questions.")
    
    parser.add_argument(
        "questions",
        nargs="+",
        help="One or more questions to ask the agent. Enclose multi-word questions in quotes."
    )
    
    args = parser.parse_args()

    # Define reasoning engine
    llm = ChatOpenAI(temperature=0)

    # Create the agent and executor
    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True
    )
    
    run_questions(args.questions)



"""
# Test with simple questions
test_questions = [
    "What is 25 + 63?", # The agent will be able to answer this question
    "What is the square root of 256?"
    "Can you convert 'hello world' to uppercase?", # The agent might be able to answer this question
                                                    # However, it is not guaranteed due to incorrect input format
    "Calculate 15 * 7", # The agent will be able to answer this question
    "titlecase: langchain is awesome", # The agent will be able to answer this question
]

# Run the tests
for question in test_questions:
    print(f"\n===== Testing: {question} =====")
    result = agent_executor.invoke({"input": question})
    print(f"Final Answer: {result['output']}")
"""


