from langchain_classic.agents import AgentExecutor
from orquestrador import AgenteOrquestrador


def main():
    agente = AgenteOrquestrador()
    orquestrador = AgentExecutor(agent=agente.agente, tools=agente.tools, verbose=True)

    pergunta = "Faça uma análise de imagem exemplo_grafico.jpg"
    resposta = orquestrador.invoke({"input": pergunta})
    print(resposta)

    print("=" * 100)

    pergunta = "Gostaria que você me explicasse como funcionam os desviios condicionais"
    resposta = orquestrador.invoke({"input": pergunta})
    print(resposta)


if __name__ == "__main__":
    main()
