from pydantic import BaseModel, Field


# for incomign request
class ProductCreate(BaseModel):
    name: str = Field(min_length=3, max_length=7)
    price: float = Field(gt=0, lt=300)
    quantity: int = Field(lt=20)


# for response model
class ProductResponse(BaseModel):
    name: str
    price: float