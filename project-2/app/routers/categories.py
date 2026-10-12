from fastapi import APIRouter


router = APIRouter(prefix="/category", tags=["Category"])


@router.get("")
def get_category():
    return {"data": "here are categories"}


@router.post("")
def create_category():
    return {"data": "Created categories"}
