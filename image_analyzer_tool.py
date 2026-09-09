from langchain.tools import BaseTool
from langchain_google_genai import ChatGoogleGenerativeAI
from my_models import GEMINI_FLASH
from my_keys import GEMINI_API_KEY
from my_helper import encode_image
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from image_details_model import ImageDetailsModel
import ast


class ImageAnalyzerTool(BaseTool):
    name: str = "ImageAnalyzerTool"
    description: str = """
    Use this tool whenever you are asked to analyze an image.

    # Required Inputs
    - 'image_name' (str): Name of the image to be analyzed, with a JPG extension. Example: test.jpg or test.jpeg
    """

    return_direct: bool = False

    def _run(self, action):
        action = ast.literal_eval(action)
        image_path = action.get("image_name", "")
        llm_gemini = ChatGoogleGenerativeAI(api_key=GEMINI_API_KEY, model=GEMINI_FLASH)

        image = encode_image(f"data/{image_path}")
        analyzer_template = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    """
                    Assume you are an image analyzer. Your main task
                    is to analyze an image and objectively extract
                    important information from it.

                    # OUTPUT FORMAT
                    Image Description: 'Put your description of the image here'
                    Labels: 'Put a list of three key terms separated by commas'
                    """,
                ),
                (
                    "user",
                    [
                        {"type": "text", "text": "Describe the image: "},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": "data:image/jpeg;base64,{provided_image}"
                            },
                        },
                    ],
                ),
            ]
        )

        image_json_parser = JsonOutputParser(pydantic_object=ImageDetailsModel)
        image_analysis_chain = analyzer_template | llm_gemini | StrOutputParser()
        response_template = PromptTemplate(
            template="""
            Generate a summary, using clear and objective language, focused
            on the general audience. The idea is for the communication of the
            result to be as easy as possible, prioritizing records for
            future reference.

            # The image result
            {image_analysis_response}

            # OUTPUT FORMAT
            {output_format}
            """,
            input_variables=["image_analysis_response"],
            partial_variables={
                "output_format": image_json_parser.get_format_instructions()
            },
        )

        summary_chain = response_template | llm_gemini | image_json_parser
        full_chain = image_analysis_chain | summary_chain

        response = full_chain.invoke({"provided_image": image})
        return response
