from pydantic import BaseModel

class UsersData(BaseModel):
    name: str
    password: str

class RequestPrompt(BaseModel):
    input: str

class ResponsePrompt(BaseModel):
    conv_id: str
    user_prompt: str
    bot_prompt: str

    class Config:
        orm_mode = True
