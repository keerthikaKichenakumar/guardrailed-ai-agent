from pydantic import BaseModel,Field
class Query(BaseModel):
    question:str=Field(min_length=3,max_length=4000)
    context:str=""
class AgentAnswer(BaseModel):
    answer:str
    supported:bool
    evidence_quotes:list[str]
    uncertainty:str
