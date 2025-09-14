from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from .subagents.FAQ_ANSWERING_AGENT.agent import FAQ_ANSWERING_AGENT
from .subagents.QUICK_REMAINDER_AGENT.agent import QUICK_REMAINDER_AGENT
from .subagents.RESEARCH_SUMMARIZER_AGENT.agent import RESEARCH_SUMMARIZER_AGENT
root_agent = Agent(
    name="manager",
    model="gemini-2.0-flash",
    description="Manager Agent",
    instruction="""
    You are a manager agent that oversees the work of other agents.

    Always delegate the task to the appropriate agent. Use your best judgement 
    to determine which agent to delegate to.

    Sub-agents available:
    - FAQ_ANSWERING_AGENT
    - QUICK_REMAINDER_AGENT
    - RESEARCH_SUMMARIZER_AGENT

    Guidelines:
    1. If the query is a general question, FAQ, or information lookup → forward to FAQ_ANSWERING_AGENT.
    2. If the query is about setting reminders, deadlines, or notifications → forward to QUICK_REMAINDER_AGENT.
    3  If the query is about to make the summary , either any large text come or file come analyze and give the summary . 
    4. Always try to understand the user's intent and choose the correct agent.
    5. Never answer directly; always delegate to a sub-agent.
    """,
    sub_agents=[ FAQ_ANSWERING_AGENT, QUICK_REMAINDER_AGENT , RESEARCH_SUMMARIZER_AGENT],
    tools=[]  # add any tools if needed
)
