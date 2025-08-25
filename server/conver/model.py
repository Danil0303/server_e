from pydantic import BaseModel


class ConvertResult(BaseModel):
    result: str
    text: str
    file_name: str
    messages: str