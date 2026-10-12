
from fastapi import APIRouter, Depends

from app.schemas.products import ProductCreate, ProductResponse
from app.dependencies import get_store_name
from app.dependencies import get_pagination

router = APIRouter(
    prefix= "/products",
    tags=["Products"]
)


@router.get("", )
def get_products(pagination:dict = Depends(get_pagination)):
    return  {
       "name": "macbook",
       "model": "tech",
       "skip":  pagination["skip"],
       "limit":  pagination["limit"]
}


@router.get("/{prod_id}", response_model=ProductResponse)
def get_products():
    return  {
       "name": "macbook",
       "model": "tech",
       "price": 400,
       "quanity": 3,
       
}


@router.post("", )
def create_products(prods:ProductCreate, store_name:str = Depends(get_store_name)):
    return {
        "message": "successfully added",
        "product": prods,
        "store_name":store_name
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