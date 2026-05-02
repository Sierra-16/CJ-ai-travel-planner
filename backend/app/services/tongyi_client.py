from core.config import settings
from langchain_community.chat_models.tongyi import ChatTongyi

class CreateChatTongyi:
    def __init__(self):
        self.api_key = settings.dashscope_api_key

    def chat_client(self):
        if not self.api_key:
            raise RuntimeError("DASHSCOPE_API_KEY 未设置，无法初始化 ChatTongyi 客户端")

        llm = ChatTongyi(
            api_key=self.api_key,
            model="qwen-plus",
            streaming=False,
            disable_streaming="tool_calling",
            max_retries=3,
        )
        return llm