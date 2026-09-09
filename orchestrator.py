from langchain_google_genai import ChatGoogleGenerativeAI
from my_models import GEMINI_FLASH
from my_keys import GEMINI_API_KEY
from langchain_core.globals import set_debug

from langchain_classic import hub
from langchain_classic.agents import create_react_agent
from langchain_classic.agents import Tool
from image_analyzer_tool import ImageAnalyzerTool
from explainer_tool import ExplainerTool

set_debug(False)


class OrchestratorAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(api_key=GEMINI_API_KEY, model=GEMINI_FLASH)
        image_analyzer_tool = ImageAnalyzerTool()
        explainer_tool = ExplainerTool()

        self.tools = [
            Tool(
                name=image_analyzer_tool.name,
                func=image_analyzer_tool.run,
                description=image_analyzer_tool.description,
                return_direct=image_analyzer_tool.return_direct,
            ),
            Tool(
                name=explainer_tool.name,
                func=explainer_tool.run,
                description=explainer_tool.description,
                return_direct=explainer_tool.return_direct,
            ),
        ]

        prompt = hub.pull("hwchase17/react")
        self.agent = create_react_agent(self.llm, self.tools, prompt)
