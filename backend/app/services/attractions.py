from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
import random

from model.attration import Attraction


def serialize_attraction(item: Attraction):
    return {
        "id": item.id,
        "province_name": item.province_name,
        "poi_id": item.poi_id,
        "name": item.name,
        "district": item.district,
        "zone": item.zone,
        "level": item.level,
        "score": item.score,
        "comment_count": item.comment_count,
        "price": item.price,
        "price_type": item.price_type,
        "is_free": item.is_free,
        "cover_image": item.cover_image,
        "detail_url": item.detail_url,
        "tags": item.tags,
        "features": item.features,
        "distance": item.distance,
        "latitude": item.latitude,
        "longitude": item.longitude,
        "heat_score": item.heat_score,
    }


async def get_recommended_attractions(db: AsyncSession):
    """随机从数据库中获取最多十条景点数据并序列化为字典列表。

    返回字段与 `tools.attraction_tool.get_attractions_list` 保持一致，便于上层使用。
    如果数据库中记录少于 10 条，则返回所有记录的随机排列。
    """
    stmt = select(Attraction)
    result = await db.execute(stmt)
    items = result.scalars().all()

    if not items:
        return []

    count = min(10, len(items))
    sampled = random.sample(items, count)

    return [serialize_attraction(i) for i in sampled]


async def get_attraction_detail(db: AsyncSession, attraction_id: str):
    """获取单个景点详细信息，支持 id 或 poi_id。"""
    if not attraction_id:
        return None

    conditions = [Attraction.poi_id == attraction_id]
    if attraction_id.isdigit():
        conditions.append(Attraction.id == int(attraction_id))

    stmt = select(Attraction).where(or_(*conditions))
    result = await db.execute(stmt)
    item = result.scalars().first()
    if not item:
        return None

    return serialize_attraction(item)