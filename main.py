from langchain_classic.agents import AgentExecutor
from orchestrator import OrchestratorAgent


def main():
    agent = OrchestratorAgent()
    orchestrator = AgentExecutor(agent=agent.agent, tools=agent.tools, verbose=True)

    question = "Analyze the image example_chart.jpg"
    answer = orchestrator.invoke({"input": question})
    print(answer)

    print("=" * 100)

    question = "I'd like you to explain how conditional branching works"
    answer = orchestrator.invoke({"input": question})
    print(answer)


if __name__ == "__main__":
    main()
