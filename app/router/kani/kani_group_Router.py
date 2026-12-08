from app.database.connect import inquiry_db
from app.models.contactModels import globalInquiry
from bson import ObjectId

from fastapi import APIRouter, Response, status

router = APIRouter(prefix="/kanigroup", tags=["KANI Group"])


@router.get("/")
def root():
    return "ok"


@router.post("/inquiry")
def recordInquiry(payload: globalInquiry):
    data = payload.dict(exclude_unset=True)
    try:
        data["_id"] = str(ObjectId())
        res = inquiry_db.insert_one(data)
        if res.acknowledged:
            return Response(status_code=status.HTTP_201_CREATED)
        return Response(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

    except:
        return Response(status_code=status.HTTP_406_NOT_ACCEPTABLE)
