from typing import Any
from services.agent_services_plan import AgentServicesPlan
from plan_result_schema import GenerateRequest
from services.tongyi_client import CreateChatTongyi


async def generate_travel_plan(user_input: GenerateRequest) -> Any:
        """用 AgentServicesPlan 生成计划；返回解析后的结构或原始文本的包装。"""
        llm = CreateChatTongyi().chat_client()
        agent = AgentServicesPlan(llm)
        # Agent 的 create_plan 接受字符串输入，这里传入 JSON 字符串
        raw = await agent.create_plan(user_input)
        return raw