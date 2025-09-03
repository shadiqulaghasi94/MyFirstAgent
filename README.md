# Agents, Tools and Toolkits

## What are AI Agents? 
 A single LLM is not meant to *reason* but just to output an answer. It also doesn't take actions. An **agent**, instead, is a more complex system that operates by performing the following tasks:
 1. **Perception and Data Collection**: The agent gathers data from its environment, which can include internal databases, web scrapes, sensor inputs, or other digital sources. It can process multimodal information, such as text, voice, video, or code, to gain a comprehensive understanding of the context and situation. 
 2. **Reasoning and Planning**: 
     - *Analysis*: The agent uses machine learning algorithms to analyze the collected data, identifying patterns and insights. 
     - *Decision-making*: It determines the best course of action to achieve its goal, applying logic and understanding based on its training and available information. 
     - *Goal Decomposition*: Complex goals are often broken down into smaller, more manageable steps for execution. 
 3. **Action and Execution**:
     - *Tool Use*: Agents interact with other software and systems using digital tools, such as accessing APIs or running specific applications, to complete tasks. They can also be human-in-the-loop tools to request human input for critical decisions.
      - *Task Completion*: Actions can range from answering questions, sending emails, booking appointments, to complex data analysis or code reviews. 
     - *Autonomy*: They operate with minimal human oversight, making independent decisions to fulfill their assigned objectives. 
 4. **Learning and Adaptation**:
     - *Continuous Improvement*: AI agents learn from the outcomes of their actions and the feedback they receive. 
     - *Adaptive Behavior*: This learning allows them to refine their strategies, adapt to new information, and improve their performance over time, creating a continuous learning loop. 
 
## AI agent components
 An AI agent is made of the following key **components**:
 - **LLM Brain**: At its core, an LLM serves as the reasoning engine. 
 - **Memory**: Agents retain information from previous interactions, enabling them to understand context and maintain continuity across tasks. 
 - **Tools & Toolkits**: These are external systems or functions the agent can use to gather information or perform actions. 
 - **Orchestration**: A platform or component manages the workflow, breaking down tasks, selecting tools, and ensuring the sequence of actions. 

## ReAct Agents
The `create_react_agent` function creates an agent that follows the Reasoning + Acting (ReAct) framework. This framework was introduced in a [2023 paper](https://arxiv.org/abs/2210.03629) and has become one of the most effective approaches for LLM-based agents. The following aspects are specific of ReAct agents and are implemented in the `langchain.agents.create_react_agent` class:
 
**Input Parameters**:
 - `llm`: The language model that powers the agent's reasoning. This is the "brain" that decides what to do.
 - `tools`: The list of tools the agent can use to interact with the world.
 - `prompt`: The instructions that guide the agent's behavior and explain the tools.
 
**How ReAct Works**:
 The ReAct framework follows a specific cycle:
 - *Reasoning*: The agent thinks about the problem and plans its approach
 - *Action*: It selects a tool and formulates the input
 - *Observation*: It receives the result of the tool execution
 - *Repeat*: It reasons about the observation and decides the next step
  
**Output Format Control**:
The ReAct agent must produce output in a structured format that includes:
 - **Thought**: The agent's reasoning process
 - **Action**: The tool to use
 - **Action Input**: The input to the tool
 - **Observation**: The result of the tool execution
 - **Final Answer**: The final response when the agent has solved the problem
 
<br>
<br>
Once the ReAct agent is created, it needs an `AgentExecutor` to manage the execution flow of the agent. This component handles the orchestration between the agent's reasoning and the actual tool execution. In LangChain, this is implemented using the `langchain.agents.AgentExecutor` class. The key responsibilities of the AgentExecutor are:

<br> 

 **Execution Loop Management**:
 - Sends the initial query to the agent
 - Parses the agent's response to identify tool calls
 - Executes the specified tools with the provided inputs
 - Feeds tool results back to the agent
 - Continues this loop until the agent reaches a final answer
 
 **Input Parameters**:
 - agent: The agent object created with create_react_agent
 - tools: The same list of tools provided to the agent
 - verbose: When set to True, displays the entire thought process, which is extremely helpful for debugging
 
 **Error Handling**:
 - Catches and manages errors that occur during tool execution
 - Can be configured with handle_parsing_errors=True to recover from agent output format errors
 - Can implement retry logic for failed tool executions
 
 **Memory and State**:
 - Maintain the conversation state across multiple steps
 - Can configure with different types of memory for storing conversation history
 
 **Early Stopping**:
 - Can enforce maximum iterations to prevent infinite loops
 - Implements timeouts to handle tool executions that take too long

<br>

# This notebook
In this notebook, we explore a simple agent built using an `OpenAI` LLM and a toolkit made of two simple tools, one that performs simple math calculations and another that reformats the input text (lower <-> uppercase).

## Setup & Usage
### 1. Clone the Repository

### 2. Set Up the Environment
Create a virtual environment and activate it:
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Required Packages
Install the dependencies listed in `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Add OpenAI key
- Create an `.env` file, then add your OpenAI key.

## Usage

### Run the Main Script
Execute the `main.py` file providing your question(s) directly in the terminal:
```bash
python main.py "My Question Here"
```
or
```bash
python main.py "My First Question Here" "My Second Question Here" "..."
```