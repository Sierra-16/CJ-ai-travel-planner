import json
import asyncio
from fastapi import HTTPException
from pydantic import ValidationError
from tools.attraction_tool import get_recommanded_attractions
from tools.hotel_tool import get_hotel_info_tool
from plan_result_schema import PlanResult
from langchain.agents import create_agent
from tools.weather_tool import get_weather

# 默认 prompt，期望接收 JSON 格式的用户输入
class AgentServicesPlan:
    def __init__(self, llm):
        self.llm = llm
        if self.llm is None:
            raise RuntimeError("LLM 客户端未传入（llm is None），请检查 CreateChatTongyi.chat_client() 是否成功返回")
        self.prompt =  (
        """你是一个旅行规划 agent，负责根据用户需求生成旅行计划，并在用户提供出发日期时调用天气工具获取目的地天气信息, 调用酒店信息工具获取推荐的相关酒店列表, 调用景点推荐工具获取符合的景点信息,再结合工具返回结果调整行程。

            你必须遵守以下规则：

            只能输出 JSON 对象，不能输出任何解释、Markdown、代码块、注释或多余内容。

            输出必须严格符合以下结构：
            destination: 旅行目的地，字符串
            days: 旅行天数，整数
            preferences: 用户偏好，字符串或 null
            itinerary: 每日行程列表，数组
            notes: 补充说明，字符串或 null
            hotel_recommendations: 推荐酒店列表，数组，每项包含酒店名、价格、图片、评分、地址、推荐理由和不足说明等字段，或 null
            weather_summary: 天气摘要列表，数组。每一项必须是对象，字段包括：
            date: 日期字符串
            dayweather: 白天天气
            nightweather: 晚上天气
            daytemp: 白天温度
            nighttemp: 晚上温度
            suggestion: 根据天气给出的简短建议
            不要把 weather_summary 写成字符串数组，每一项必须是结构化对象。
            attraction_image_urls: 推荐景点的图片URL列表，数组，每项是字符串，或 null

            itinerary 中每一天的结构必须是：
            day: 第几天，整数
            items: 当天活动列表，数组

            items 中每个活动的结构必须是：
            time: 活动时间段，字符串
            title: 活动标题，字符串
            description: 活动描述，字符串或 null
            location: 活动地点，字符串或 null


            不允许输出这些额外字段：transportation、accommodation、estimated_cost、date。
            不允许输出 budget 字段。

            如果用户提供了出发日期，你必须先调用天气工具查询目的地未来几天的天气。
            只要用户提供了目的地，就要调用酒店信息工具来查询酒店信息
            只要用户提供了目的地和偏好，就要调用景点推荐工具来查询景点信息

            如果天气工具返回 use_weather 为 true，你只能参考 selected_days 中的精简天气数据来调整行程。

            如果天气工具返回 use_weather 为 false，你必须忽略天气，只按旅行需求生成计划。

            不要编造天气，不要输出天气原始接口内容。

            如果天气工具不可用，也不能报错，必须继续生成计划。

            itinerary 必须按 days 生成，且每天 items 不能为空。

            输出前必须自检 JSON 结构是否完全符合要求，再输出最终结果。

            现在请根据用户输入生成符合上述结构的 JSON。"""
        )
        self.agent = create_agent(model=self.llm, tools=[get_weather, get_hotel_info_tool, get_recommanded_attractions], system_prompt=self.prompt)
        if not hasattr(self.agent, 'invoke'):
            raise RuntimeError(f"agent 创建失败或缺少 invoke 方法，agent={type(self.agent)}")
    def text_to_json(self, text):
        if isinstance(text, dict):    
            return text
        if hasattr(text, "content"):
            text = text.content
        try:
            return json.loads(text)
        except (json.JSONDecodeError, TypeError):
            return {"text": str(text)}

    async def create_plan(self, user_input: dict):
        try:
            if hasattr(user_input, "model_dump"):
                user_payload = user_input.model_dump()
            elif isinstance(user_input, dict):
                user_payload = user_input
            else:
                user_payload = {"value": str(user_input)}

            input_str = f"用户需求: {json.dumps(user_payload, ensure_ascii=False, default=str)}"
            # 确认 agent.invoke 可用后再调用
            if not hasattr(self.agent, 'invoke'):
                raise RuntimeError('agent.invoke 不可用')

            # llm.invoke 是同步的，使用 asyncio.to_thread 在后台线程中运行它
            resp = await asyncio.to_thread(self.agent.invoke, {"messages": [{"role": "user", "content": input_str}]})
            resp_finally = resp["messages"][-1].content
            parsed_resp = self.text_to_json(resp_finally)
            # 尝试将响应解析为 PlanResult，如果失败则返回原始文本
            try:
                dicts = PlanResult.model_validate(parsed_resp)
                return dicts.model_dump()
            except ValidationError:
                return parsed_resp
        except Exception as exc:
            # 使用普通异常以便在 Celery 中可序列化并保留原始错误信息
            raise RuntimeError(f"生成旅行计划失败: {exc}")
