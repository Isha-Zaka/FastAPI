from fastapi import APIRouter


router = APIRouter(
    prefix= "/orders", tags=["Orders"]
)

orders_list = ["ipad", "iphone", "microphone", "macbook", "dualsim"]

@router.get("")
def get_orders():
    return {"orders": orders_list}


@router.get("/{order_id}")
def get_order(order_id:int):
    return orders_list[order_id]

