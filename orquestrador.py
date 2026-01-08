from langchain_google_genai import ChatGoogleGenerativeAI
from my_models import GEMINI_FLASH
from my_keys import GEMINI_API_KEY
from langchain_core.globals import set_debug

from langchain_classic import hub
from langchain_classic.agents import create_react_agent
from langchain_classic.agents import Tool
from ferramenta_analisadora_imagem import FerramentaAnalisadoraImagem
from ferramenta_explicadora import FerramentaExplicadora

set_debug(False)


class AgenteOrquestrador:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(api_key=GEMINI_API_KEY, model=GEMINI_FLASH)
        ferramenta_analisadora_imagem = FerramentaAnalisadoraImagem()
        ferramenta_explicadora = FerramentaExplicadora()

        self.tools = [
            Tool(
                name=ferramenta_analisadora_imagem.name,
                func=ferramenta_analisadora_imagem.run,
                description=ferramenta_analisadora_imagem.description,
                return_direct=ferramenta_analisadora_imagem.return_direct,
            ),
            Tool(
                name=ferramenta_explicadora.name,
                func=ferramenta_explicadora.run,
                description=ferramenta_explicadora.description,
                return_direct=ferramenta_explicadora.return_direct,
            ),
        ]

        prompt = hub.pull("hwchase17/react")
        self.agente = create_react_agent(self.llm, self.tools, prompt)
