
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field

class GenerateRequest(BaseModel):
    destination: str = Field(..., description="旅行目的地")
    days: int = Field(..., gt=0, description="旅行天数")
    preferences: Optional[str] = Field(None, description="偏好设置")
    start_date: Optional[datetime] = Field(default=datetime.now(), description="旅行开始日期，格式 YYYY-MM-DD")

class PlanActivity(BaseModel):
    """单个行程活动项"""

    time: str = Field(..., description="活动时间段，例如 09:00-12:00")
    title: str = Field(..., description="活动标题")
    description: Optional[str] = Field(None, description="活动描述")
    location: Optional[str] = Field(None, description="活动地点")


class PlanDay(BaseModel):
    """单日行程"""

    day: int = Field(..., description="第几天")
    items: List[PlanActivity] = Field(..., description="当天的活动列表")



class WeatherSummaryItem(BaseModel):
    date: str = Field(..., description="日期")
    dayweather: Optional[str] = Field(None, description="白天天气")
    nightweather: Optional[str] = Field(None, description="晚上天气")
    daytemp: Optional[str] = Field(None, description="白天温度")
    nighttemp: Optional[str] = Field(None, description="晚上温度")
    suggestion: Optional[str] = Field(None, description="天气建议")


class PlanResult(BaseModel):
    """主计划生成结果"""

    destination: str = Field(..., description="旅行目的地")
    days: int = Field(..., description="旅行天数")
    preferences: Optional[str] = Field(None, description="偏好设置")
    itinerary: List[PlanDay] = Field(..., description="每日行程")
    notes: Optional[str] = Field(None, description="补充说明")
    weather_summary: List[WeatherSummaryItem] = Field(default_factory=list, description="天气摘要列表，每项包含 date、dayweather、nightweather、daytemp、nighttemp 等字段")
    hotel_recommendations: Optional[List[dict]] = Field(None, description="酒店推荐列表，每项包含酒店名、价格、图片、评分、地址、推荐理由和不足说明等字段")
    attraction_image_urls: Optional[List[str]] = Field(None, description="推荐景点的图片URL列表")