from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import get_db
from services.attractions import get_attraction_detail as fetch_attraction_detail
from services.attractions import get_recommended_attractions

router = APIRouter(prefix="/api/attraction", tags=["attraction"])


@router.get("/recommend")
async def recommend_attractions(db: AsyncSession = Depends(get_db)):
    """推荐景点接口，返回随机的十条景点数据。"""
    attractions = await get_recommended_attractions(db)
    return {"success": True, "data": attractions}


@router.get("/detail/{attraction_id}")
async def attraction_detail(attraction_id: str, db: AsyncSession = Depends(get_db)):
    """获取景点详情接口。"""
    attraction = await fetch_attraction_detail(db, attraction_id)
    if not attraction:
        raise HTTPException(status_code=404, detail="景点不存在")

    return {"success": True, "data": attraction}
