from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class LoginRequest(BaseModel):
    username: str
    password: str
class QuestionRequest(BaseModel):
    question: str
    answer: str

@app.post("/login")
async def login(dados: LoginRequest):
    if dados.username == '' and dados.password == '':
        return {"mensagem": "Login realizado com sucesso!", "usuario": dados.username}
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Usuário ou senha incorretos"
    )

@app.post("/question")
async def create_question(dados: QuestionRequest):
   return {"mensagem": "Pergunta enviada ao agente, aguarde a resposta"}