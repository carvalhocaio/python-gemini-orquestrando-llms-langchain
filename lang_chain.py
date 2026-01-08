from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.chat_models import ChatMaritalk
from my_models import GEMINI_FLASH, MARITACA_SABIA
from my_keys import GEMINI_API_KEY, MARITACA_API_KEY
from my_helper import encode_image
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.globals import set_debug

set_debug(True)

llm_gemini = ChatGoogleGenerativeAI(api_key=GEMINI_API_KEY, model=GEMINI_FLASH)

resposta = llm_gemini.invoke(
    "Quais canais de Youtube você recomenda para que eu possa saber mais a respeito de smartphones?"
)
print("Gemini: ", resposta.content)

llm_maritalk = ChatMaritalk(api_key=MARITACA_API_KEY, model=MARITACA_SABIA)

resposta = llm_maritalk.invoke(
    "Quais canais de Youtube você recomenda para que eu possa saber mais a respeito de smartphones?"
)
print("-" * 25)
print("Maritaca: ", resposta.content)

imagem = encode_image("dados/exemplo_grafico.jpg")
template_analisador = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            Assuma que você é um analisador de imagens. A sua tarefa principal
            consite em: analisar uma imagem e extrair informações importantes
            de forma objetiva.

            # FORMATO DE SAÍDA
            Descrição da Imagem: 'Coloque a sua descrição da imagem aqui'
            Rótulos: 'Coloque uma lista com três termos chave separados por vírgula'
            """,
        ),
        (
            "user",
            [
                {"type": "text", "text": "Descreva a imagem: "},
                {
                    "type": "image_url",
                    "image_url": {"url": "data:image/jpeg;base64,{imagem_informada}"},
                },
            ],
        ),
    ]
)

cadeia_analise_imagem = template_analisador | llm_gemini | StrOutputParser()
template_resposta = PromptTemplate(
    template="""
    Gere um resumo, utilizando uma linguagem clara e objetiva, focada
    no público brasileiro. A ideia é que a comunicação do resultado
    seja o mais fácil possível, priorizando regitros para consultas
    posteriores.

    # O Resultado da imagem
    {resposta_cadeia_analise_imagem}
    """,
    input_variables=["resposta_cadeia_analise_imagem"],
)

llm_maritaca = ChatMaritalk(api_key=MARITACA_API_KEY, model=MARITACA_SABIA)
cadeia_resumo = template_resposta | llm_maritaca | StrOutputParser()

cadeia_completa = cadeia_analise_imagem | cadeia_resumo

responta = cadeia_completa.invoke({"imagem_informada": imagem})
print(resposta)
