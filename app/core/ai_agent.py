
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langchain_core.messages import AIMessage

from app.config.settings import settings


def get_response_from_ai_agents(
    llm_id,
    messages,
    allow_search,
    system_prompt
):

    # Step 1: Initialize the language model
    llm = ChatGroq(
        model=llm_id,
        api_key=settings.GROQ_API_KEY
    )

    # Step 2: Configure available tools
    tools = (
        [TavilySearch(max_results=2)]
        if allow_search
        else []
    )

    # Step 3: Create the agent
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt
    )

    # Step 4: Convert conversation history
    conversation = [
        {
            "role": message.role,
            "content": message.content
        }
        for message in messages
    ]

    # Step 5: Execute the agent
    response = agent.invoke({
        "messages": conversation
    })

    # Step 6: Extract the final AI response
    ai_messages = [
        message
        for message in response["messages"]
        if isinstance(message, AIMessage)
        and not message.tool_calls
    ]

    if not ai_messages:
        return "No response generated."

    return ai_messages[-1].content
