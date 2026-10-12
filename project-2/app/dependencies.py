from fastapi import Query

def get_store_name():
    return "Fast API store"


def get_pagination(skip:int= Query(default=0,le=20), limit:int = Query(default=0,ge=0)):
    return {
        "skip":skip,
        "limit": limit
    }