import os
import json
import sys
from pathlib import Path
from dotenv import load_dotenv
import requests
from langchain.tools import tool
from langchain.agents import create_agent

if __package__ in (None, ""):
    current_file = Path(__file__).resolve()
    sys.path.append(str(current_file.parents[3]))
    sys.path.append(str(current_file.parents[1]))

from services.tongyi_client import CreateChatTongyi
load_dotenv()
key = os.getenv("GAODE_API_KEY")
url = os.getenv("MAP_API_URL")


# def _extract_json_from_agent_response(resp):
#     if isinstance(resp, dict):
#         messages = resp.get("messages", [])
#         if messages:
#             for message in reversed(messages):
#                 content = getattr(message, "content", None)
#                 if content:
#                     return json.loads(content)

#         content = resp.get("content")
#         if content:
#             return json.loads(content)

#     content = getattr(resp, "content", None)
#     if content:
#         return json.loads(content)

#     raise ValueError("Agent response does not contain JSON content")

def get_hotel_info(destination: str):
    # 这里可以调用第三方酒店信息API，以下是一个示例请求
    response = requests.get(url, params={"key": key, "keywords": "酒店", "city": destination, "extensions": "all", "output": "JSON"})
    hotel_list = []
    for poi in response.json().get("pois", []):
        biz_ext = poi.get("biz_ext", {}) or {}
        photos = poi.get("photos", []) or []

        hotel_list.append({
            "id": poi.get("id"),
            "name": poi.get("name"),
            "address": poi.get("address"),
            "city": poi.get("cityname"),
            "district": poi.get("adname"),
            "business_area": poi.get("business_area"),
            "rating": biz_ext.get("rating"),
            "price": biz_ext.get("lowest_price") or biz_ext.get("cost"),
            "hotel_ordering": biz_ext.get("hotel_ordering"),
            "tag": poi.get("keytag"),
            "type": poi.get("type"),
            "location": poi.get("location"),
            "tel": poi.get("tel"),
            "photos": [item.get("url") for item in photos[:3] if item.get("url")],
        })

    return hotel_list
@tool(description="根据目的地查询酒店信息的工具函数，输入一个目的地，偏好，返回推荐酒店信息列表。")
def get_hotel_info_tool(destination: str, budget: float, preferences: str):
    hotels = get_hotel_info(destination)
    # 这里可以根据预算和偏好对酒店列表进行过滤和排序
    hotels_text = json.dumps(hotels, ensure_ascii=False, indent=2)
    prompt = f"""你是一个酒店推荐 agent。

                你的任务是：根据输入的偏好和候选酒店列表，筛选出最适合的酒店，并返回给主计划 agent 用于生成最终旅行计划。

                你必须遵守以下规则：
                1. 只能使用输入中的候选酒店信息，不能编造酒店、价格、图片、评分、地址等内容。
                2. 优先满足用户的预算和硬性偏好。
                3. 如果预算不明确，优先推荐性价比高、评分较好的酒店。
                4. 如果候选酒店中没有完全匹配的选项，就选择最接近要求的酒店，并说明原因。
                5. 输出必须是严格的 JSON，不要输出多余解释、不要加 Markdown、不要加代码块。
                6. 返回的酒店数量建议为 3 家，最多不超过 5 家。
                7. 每家酒店都要包含酒店名、价格、图片、评分、地址、推荐理由和不足说明。
                8. 如果某个字段在候选数据中不存在，可以返回 null，但不要杜撰. 
                9. 候选里没有价格就必须返回 null
               10. 不能估价
               11. 不能在理由里写未提供的数据

                你要输出的 JSON 结构必须符合下面格式：

                {{
                "destination": "目的地",
                "budget": "预算",
                "preferences": ["偏好1", "偏好2"],
                "recommended_hotels": [
                    {{
                    "name": "酒店名",
                    "price": 1234,
                    "rating": 4.8,
                    "address": "酒店地址",
                    "photos": ["图片url1", "图片url2"],
                    "tags": ["标签1", "标签2"],
                    "reason": "推荐理由",
                    "weakness": "不足说明"
                    }}
                ],
                "summary": "整体推荐结论"
                }}"""
    agent = create_agent(system_prompt=prompt, model=CreateChatTongyi().chat_client())
    resp = agent.invoke({"messages": [{"role": "user", "content": f"根据以下信息推荐酒店：偏好{preferences}，候选酒店列表{hotels_text}"}]})
    content = resp["messages"][-1].content
    print("酒店信息工具调用成功")
    return json.dumps(json.loads(content), ensure_ascii=False, indent=2)

if __name__ == "__main__":
 pass