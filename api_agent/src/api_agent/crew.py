from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import MCPServerAdapter
from typing import List


server_params = {
    "url": "http://127.0.0.1:8000/mcp",
    "transport": "streamable-http"
}

@CrewBase
class ApiAgent():
    """ApiAgent crew"""

    agents: List[BaseAgent]
    tasks: List[Task]


    @agent
    def database_query_agent(self) -> Agent:
        try:
            mcp_server_adapter = MCPServerAdapter(server_params)
            tools = mcp_server_adapter.tools
            print(f"Available tools (manual Streamable HTTP): {[tool.name for tool in tools]}")
            return Agent(
                config=self.agents_config['database_query_agent'], # type: ignore[index]
                tools=tools,
                verbose=True
            )
        except Exception as e:
            raise Exception(f"Failed to start MCP Server Adapter: {e}")

    @task
    def database_query_task(self) -> Task:
        return Task(
            config=self.tasks_config['database_query_task'], # type: ignore[index]
            output_file='database_query.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the ApiAgent crew"""
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
