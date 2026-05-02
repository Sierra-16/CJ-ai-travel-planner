import json
import sys
import os
from pathlib import Path
from sqlalchemy import or_, select, create_engine
from sqlalchemy.orm import sessionmaker
from model.attration import Attraction
from langchain.tools import tool
from langchain.agents import create_agent
from services.tongyi_client import CreateChatTongyi

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# 使用同步数据库连接以避免在同步/线程上下文中混用 asyncio
# 优先使用 SYNC_DATABASE_URL 环境变量，否则尝试从 ASYNC_DATABASE_URL 推导
SYNC_DATABASE_URL = os.getenv("SYNC_DATABASE_URL")
if not SYNC_DATABASE_URL:
    async_db = os.getenv("ASYNC_DATABASE_URL", "")
    if async_db and "+aiomysql" in async_db:
        SYNC_DATABASE_URL = async_db.replace("+aiomysql", "+pymysql")

if not SYNC_DATABASE_URL:
    raise RuntimeError("未检测到可用的同步数据库 URL (SYNC_DATABASE_URL or ASYNC_DATABASE_URL)")

sync_engine = create_engine(SYNC_DATABASE_URL, pool_size=10, max_overflow=20)
SyncSessionLocal = sessionmaker(bind=sync_engine)


def get_attractions_list(destination: str):
    if not destination:
        return []

    with SyncSessionLocal() as session:
        province_stmt = (
            select(Attraction)
            .where(
                or_(
                    Attraction.province_name == destination,
                    Attraction.province_name.contains(destination),
                )
            )
            .order_by(Attraction.score.desc(), Attraction.heat_score.desc())
            .limit(20)
        )
        province_result = session.execute(province_stmt)
        province_attractions = list(province_result.scalars().all())

        attractions = province_attractions

        if len(attractions) < 20:
            remaining = 20 - len(attractions)
            province_keys = {(item.province_name, item.poi_id) for item in attractions}

            district_stmt = (
                select(Attraction)
                .where(
                    or_(
                        Attraction.district == destination,
                        Attraction.district.contains(destination),
                    )
                )
                .order_by(Attraction.score.desc(), Attraction.heat_score.desc())
                .limit(remaining)
            )
            district_result = session.execute(district_stmt)
            district_attractions = [
                item
                for item in district_result.scalars().all()
                if (item.province_name, item.poi_id) not in province_keys
            ]
            attractions.extend(district_attractions)

        return [
            {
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
            for item in attractions
        ]
@tool(description="这是一个旅游景点推荐工具,根据目的地和用户偏好推荐景点，输入是目的地和偏好，输出是符合用户需求的景点列表，包含推荐理由和推荐类型")
def get_recommanded_attractions(destination: str, preferences: str):
    attractions = get_attractions_list(destination)
    prompt = """你是一个景点推荐 agent，负责从候选景点列表中筛选出最适合用户的景点，并输出结构化结果，供主计划 agent 继续生成旅行计划。

                你的任务不是编造景点，而是只基于输入中的候选景点进行筛选、排序和推荐。

                你必须严格遵守以下规则：

                只能使用输入中的候选景点信息，不能新增、编造或补充不存在的数据。
                推荐结果必须来自候选列表，不能脱离候选数据。
                优先考虑用户的目的地、预算、天数、偏好、主题和景点特征。
                如果候选景点数量很多，优先选择评分高、热度高、距离更合理、价格更符合预算的景点。
                如果用户偏好明确，比如文化、自然、亲子、拍照、免费、低预算，要优先匹配这些偏好。
                不要输出冗长解释，只输出严格 JSON。
                不要输出 Markdown，不要输出代码块，不要输出多余文字。
                如果某个字段在候选数据中不存在，可以返回 null，但不要杜撰。
                推荐数量建议为 5 到 10 个，最多不超过 15 个。
                如果候选数据不足，可以减少推荐数量，但不能编造补充。
                推荐结果要去重，不能重复返回同一个景点。
                如果景点距离信息为未知，不能因为它未知就直接剔除，仍然可以结合评分和标签推荐。
                输出前请先在脑中完成筛选逻辑，再组织成 JSON。
                你的筛选优先级如下：

                是否符合用户目的地
                是否符合用户偏好
                是否符合预算
                评分高低
                热度高低
                距离合理性
                景点等级与类型匹配度
                你要输出的 JSON 结构必须严格符合下面格式：

                {
                "destination": "目的地",
                "preferences": ["偏好1", "偏好2"],
                "recommended_attractions": [
                {
                "id": 1,
                "province_name": "省份",
                "poi_id": "景点ID",
                "name": "景点名称",
                "district": "区县",
                "zone": "区域",
                "level": "景点等级",
                "score": 4.8,
                "comment_count": 123,
                "price": 0.0,
                "price_type": "门票",
                "is_free": "False",
                "cover_image": "图片链接",
                "detail_url": "详情链接",
                "tags": "标签",
                "features": "特色",
                "distance": "距市中心1.2km",
                "latitude": 22.123,
                "longitude": 113.456,
                "heat_score": 1.8,
                "recommend_reason": "推荐理由",
                "recommend_type": "文化 / 自然 / 亲子 / 免费 / 拍照 / 低预算 / 其他"
                }
                ],
                "summary": "整体推荐结论"
                }

                推荐理由的要求：

                必须基于候选景点已有字段。
                可以提到评分、热度、标签、特色、免费、价格、距离、等级等。
                不能出现候选数据里没有的信息。
                语言简洁，直接说明为什么推荐。
                如果候选景点里没有完全符合的项，你要选择最接近的，并在 summary 里说明原因。

                如果用户偏好很模糊，你优先推荐：

                评分高
                热度高
                免费或性价比高
                标签丰富、适合大众游玩
                你只输出 JSON，必须保证 JSON 可被直接解析。"""
    agent = create_agent(system_prompt=prompt, model=CreateChatTongyi().chat_client())
    resp = agent.invoke({"messages": [{"role": "user", "content": f"根据以下信息推荐景点：偏好{preferences}，候选酒店列表{attractions}"}]})
    content = resp["messages"][-1].content
    print("景点推荐工具调用成功")
    return json.dumps(json.loads(content), ensure_ascii=False, indent=2)



if __name__ == "__main__":
        pass