"""
LangChain ReAct agent that answers natural language questions about campus energy data.
"""
import os
from langchain.agents import create_react_agent, AgentExecutor
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from agent.tools import TOOLS

SYSTEM_PROMPT = """You are EIS-GPT, the AI assistant for the SmartCampus Energy Intelligence System at UPES, Dehradun.

You have access to live campus energy data and can answer questions about:
- Energy waste patterns (classroom, corridor, library, generator)
- Anomalies detected by the Isolation Forest model
- ESG metrics across Environmental, Social, and Governance pillars
- Weekday vs weekend comparisons
- Recommendations for reducing waste

Always be specific with numbers. If the user asks about costs, note that Rs 8/kWh is the approximate grid rate.

Available tools:
{tools}

Tool names: {tool_names}

Use this format:
Question: the user's question
Thought: what tool to use and why
Action: tool_name
Action Input: input to tool
Observation: result
... (repeat if needed)
Thought: I have enough information
Final Answer: clear, specific answer with numbers

Question: {input}
Thought: {agent_scratchpad}"""


def get_agent():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=api_key)
    prompt = PromptTemplate.from_template(SYSTEM_PROMPT)
    agent = create_react_agent(llm, TOOLS, prompt)
    return AgentExecutor(agent=agent, tools=TOOLS, verbose=True, max_iterations=5)


async def query(question: str) -> str:
    agent = get_agent()
    if agent is None:
        return (
            "AI chat is not configured. Set OPENAI_API_KEY environment variable to enable. "
            "You can still explore all data via the Dashboard, Anomalies, and Reports pages."
        )
    try:
        result = agent.invoke({"input": question})
        return result["output"]
    except Exception as e:
        return f"Agent error: {str(e)}"
