import asyncio

from core.celery_app import celery_app
from services.travel_generator import generate_travel_plan


@celery_app.task(name="travel.generate_plan")
def generate_travel_plan_task(user_input: dict):
	"""Celery 后台任务：生成旅行计划。"""
	return asyncio.run(generate_travel_plan(user_input))