from pydantic import BaseModel

class SQLRequest(BaseModel):
    question:str
    database:str="MySQL"

class SQLResponse(BaseModel):
    question:str
    sql:str