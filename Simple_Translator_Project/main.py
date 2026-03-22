from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from fastapi import FastAPI
from langserve import add_routes

# .env dosyasını yükle
load_dotenv()

# GROQ API anahtarını al
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError(
        "GROQ_API_KEY bulunamadı! Lütfen .env dosyanıza GROQ_API_KEY ekleyin."
    )

# Modeli başlat
model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.1,
    groq_api_key=groq_api_key
)

# Mesajlar

#Path I

# messages = [
#     SystemMessage(content="Translate the following from English to Spanish"),
#     HumanMessage(content="Hi!")
# ]

# Path II prompt template ile mesaj yollama

system_prompt = "Translate the following from English into {language}"
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt), ("user", "{text}")
    ]
)

# Parser oluştur
parser = StrOutputParser()

# Chain oluştur
chain = prompt_template | model | parser

# App açıklaması
app = FastAPI(
    title='Translator App!',
    version='1.0.0',
    description='Translated Chat Bot'
)

# Chain uzantısı eklendi
add_routes(
    app,
    chain,
    path='/chain'
)


# Çalıştır

# if __name__ == "__main__":
#     print(chain.invoke({"language" : "italian", "text" : "Hello World"}))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)


#http://localhost:8000/chain/playground
    