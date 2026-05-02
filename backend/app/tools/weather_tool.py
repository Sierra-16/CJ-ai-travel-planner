import os
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()
url = os.getenv("WEATHER_API_URL")
key = os.getenv("GAODE_API_KEY")
CITY_CODE_FILE = Path(__file__).resolve().with_name("AMap_adcode_citycode.xlsx")

@tool(description="查询天气信息的工具函数，输入一个地区名称以及天数，返回该地区的天气信息。")
def get_weather(region: str, days: int):
    city_code = get_city_code(region)
    if not city_code:
        return f"无法找到 {region} 的城市代码，请检查输入的地区名称是否正确。"
    resp = requests.get(url, params={"key": key, "city": city_code, "extensions": "all", "output": "JSON"})
    forecast = resp.json().get("forecasts", [])
    casts = forecast[0].get("casts", [])
    selected_forecast= []
    for cast in casts[:days]:
        selected_forecast.append({
            "date": cast.get("date"),
            "week": cast.get("week"),
            "dayweather": cast.get("dayweather"),
            "nightweather": cast.get("nightweather"),
            "daytemp": cast.get("daytemp"),
            "nighttemp": cast.get("nighttemp"),
        })
    print("天气工具查询成功")
    return {
    "use_weather": True,
    "city": forecast[0].get("city"),
    "province": forecast[0].get("province"),
    "reporttime": forecast[0].get("reporttime"),
    "forecast_horizon_days": len(casts),
    "selected_days": selected_forecast
}
    

def get_city_code(region: str):
        if not CITY_CODE_FILE.exists():
            raise FileNotFoundError(f"城市编码文件不存在: {CITY_CODE_FILE}")

        df = pd.read_excel(CITY_CODE_FILE)
        match = df[df["中文名"].str.contains(region, na=False)]
        if not match.empty:
            return match.iloc[0]["adcode"]
        return None


  
