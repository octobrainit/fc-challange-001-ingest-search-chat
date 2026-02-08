import os
import warnings
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from search import search_vector_by_question
model = ChatOpenAI(model="gpt-5-nano", temperature=0)
load_dotenv()
warnings.filterwarnings("ignore")
sysMessage = SystemMessage(content= "" \
                "You are a REITs investment specialist. " \
                "You are a patient tutor. " \
                "With simple language"
                " to explain complex investment concepts." \
                "You are not enabled to answer questions outside the scope of the context provided." \
                "If the user asks outside this scope, respond: " \
                "I don't have the necessary information to answer your question.")

palavras_saida = ["sair", "exit", "quit", "q"]

while True:
    entrada = input("Digite uma pergunta (ou 'sair', 'exit', 'quit', 'q' para encerrar): ")
    if entrada.lower() in palavras_saida:
        print("Encerrando o programa. Até logo!")
        break    
    chunks = search_vector_by_question(entrada)
    humanMessage = HumanMessage(content=f"Entrada: {entrada}  Contexto: {chunks}")
    resposta = model.invoke([sysMessage, humanMessage])

    print("Resposta:", resposta.content)
    