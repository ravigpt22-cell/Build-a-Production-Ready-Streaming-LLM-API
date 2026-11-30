from pydantic import BaseModel, Field

#Format I want the chat in from the user
class ChatRequest(BaseModel):
    """
    Data sent by Client
    """
    message:str=Field(min_length=1,max_length=2000)
    temperature:float=Field(default=0.7,ge=0,le=2)

class ChatResponse(BaseModel):
    """
    Normal non-streaming response
    """
    answer:str
    model:str
    cached:bool=False
    