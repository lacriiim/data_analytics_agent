
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema import StrOutputParser
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated
import operator
from langchain_core.messages import BaseMessage
from langchain.tools import Tool
from tools import (
    load_csv_info, 
    get_statistics, 
    get_correlations, 
    query_column, 
    check_missing_values, 
    filter_data
)

class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], operator.add]

class DataAnalyticsAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini/gemini-2.0-flash",
            temperature=0.1,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
        self.tools = [
            load_csv_info, 
            get_statistics, 
            get_correlations, 
            query_column, 
            check_missing_values, 
            filter_data
        ]
        self.graph = self._build_graph()

    def _build_graph(self):
        graph = StateGraph(AgentState)
        graph.add_node("agent", self._agent_node)
        graph.add_node("tools", self._tools_node)
        graph.set_entry_point("agent")
        graph.add_conditional_edge(
            "agent",
            self._should_continue,
            {
                "continue": "tools",
                "end": END
            }
        )
        graph.add_edge('tools', 'agent')
        return graph.compile()

    def _should_continue(self, state):
        messages = state['messages']
        last_message = messages[-1]
        if "tool_calls" not in last_message.additional_kwargs:
            return "end"
        else:
            return "continue"

    def _agent_node(self, state):
        return {"messages": [self.llm.invoke(state['messages'])]}

    def _tools_node(self, state):
        messages = state['messages']
        last_message = messages[-1]
        tool_calls = last_message.additional_kwargs["tool_calls"]
        tool_outputs = []
        for tool_call in tool_calls:
            tool_name = tool_call['function']['name']
            tool_args = tool_call['function']['arguments']
            tool_found = False
            for tool in self.tools:
                if tool.name == tool_name:
                    tool_found = True
                    try:
                        result = tool.run(tool_args)
                        tool_outputs.append({"tool_call_id": tool_call['id'], "output": str(result)})
                    except Exception as e:
                        tool_outputs.append({"tool_call_id": tool_call['id'], "output": f"Error: {e}"})
                    break
            if not tool_found:
                tool_outputs.append({"tool_call_id": tool_call['id'], "output": f"Tool {tool_name} not found"})
        return {"messages": [("tool", tool_outputs)]}

    def invoke(self, dataset_context, user_query):
        system_prompt = f"""
        You are a data analyst. Your task is to analyze the dataset with the following context:
        {dataset_context}
        """
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", user_query),
        ])
        chain = prompt | self.llm | StrOutputParser()
        return chain.invoke({"user_query": user_query})
