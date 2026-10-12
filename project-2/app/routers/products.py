
from fastapi import APIRouter

from app.schemas.products import ProductCreate, ProductResponse

router = APIRouter(
    prefix= "/products",
    tags=["Products"]
)



@router.get("", response_model=ProductResponse)
def get_products():
    return  {
       "name": "macbook",
       "model": "tech",
       "price": 400,
       "quanity": 3
}


@router.post("", )
def create_products(prods:ProductCreate):
    return {
        "message": "successfully added",
        "product": prods
    }


@router.put("/{prod_id}")
def update_products():
    return {
        "message": "successfully updated"
    }


@router.delete("/{prod_id}")
def delete_products():
    return {
        "message": "successfully deleted",
    }