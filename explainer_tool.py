from langchain.tools import BaseTool
from langchain_classic.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models import ChatMaritalk
from my_models import MARITACA_SABIA
from my_keys import MARITACA_API_KEY
import ast


class ExplainerTool(BaseTool):
    name: str = "ExplainerTool"
    description: str = """
    Use this tool whenever you are asked to explain a topic to people.

    # Required Input
    - 'topic' (str): Main topic provided in the user's question
    """

    return_direct: bool = True

    def _run(self, action):
        action = ast.literal_eval(action)
        topic_parameter = action.get("topic", "")

        llm = ChatMaritalk(api_key=MARITACA_API_KEY, model=MARITACA_SABIA)
        response_template = PromptTemplate(
            template="""
            Take on the role of a teacher who cares about the user's learning experience.

            Topic question: {topic}
            """,
            input_variables=["topic"],
        )

        chain = response_template | llm | StrOutputParser()
        response = chain.invoke({"topic": topic_parameter})
        return response
