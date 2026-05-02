import asyncio
import csv
import sys
from pathlib import Path

from sqlalchemy import select

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
	sys.path.insert(0, str(PROJECT_ROOT))

from backend.app.core.database import AsyncSessionLocal, async_engine
from backend.app.model.attration import Attraction


INPUT_FILE = Path(__file__).with_name("attractions_clean.csv")
BATCH_SIZE = 500


def normalize_text(value):
	if value is None:
		return "none"

	value = str(value).strip()
	return value if value else "none"


def normalize_free(value):
	if value is None:
		return "False"

	value = str(value).strip()
	return value if value else "False"


def normalize_float(value):
	if value is None:
		return 0.0

	value = str(value).strip()
	if not value or value.lower() == "none":
		return 0.0

	try:
		return float(value)
	except ValueError:
		return 0.0


def load_rows_from_csv(file_path: Path = INPUT_FILE) -> list[Attraction]:
	items: list[Attraction] = []

	with file_path.open("r", newline="", encoding="utf-8-sig") as file:
		reader = csv.DictReader(file)
		for row in reader:
			items.append(
				Attraction(
					province_name=normalize_text(row.get("province_name")),
					poi_id=normalize_text(row.get("poi_id")),
					name=normalize_text(row.get("name")),
					district=normalize_text(row.get("district")),
					zone=normalize_text(row.get("zone")),
					level=normalize_text(row.get("level")),
					score=normalize_float(row.get("score")),
					comment_count=normalize_float(row.get("comment_count")),
					price=normalize_float(row.get("price")),
					price_type=normalize_text(row.get("price_type")),
					is_free=normalize_free(row.get("is_free")),
					cover_image=normalize_text(row.get("cover_image")),
					detail_url=normalize_text(row.get("detail_url")),
					tags=normalize_text(row.get("tags")),
					features=normalize_text(row.get("features")),
					distance=normalize_text(row.get("distance")),
					latitude=normalize_float(row.get("latitude")),
					longitude=normalize_float(row.get("longitude")),
					heat_score=normalize_float(row.get("heat_score")),
				)
			)

	return items


async def import_attractions(file_path: Path = INPUT_FILE) -> int:
	items = load_rows_from_csv(file_path)
	if not items:
		return 0

	async with AsyncSessionLocal() as session:
		result = await session.execute(select(Attraction.province_name, Attraction.poi_id))
		existing_keys = set(result.all())

		new_items = []
		seen_keys = set()
		for item in items:
			item_key = (item.province_name, item.poi_id)
			if item_key in existing_keys or item_key in seen_keys:
				continue
			seen_keys.add(item_key)
			new_items.append(item)

		if not new_items:
			return 0

		inserted_count = 0
		for start_index in range(0, len(new_items), BATCH_SIZE):
			batch = new_items[start_index : start_index + BATCH_SIZE]
			for item in batch:
				session.add(item)
			try:
				await session.commit()
				inserted_count += len(batch)
			except Exception:
				await session.rollback()
				raise

	return inserted_count


async def main() -> None:
	try:
		count = await import_attractions()
		print(f"已写入 {count} 条数据到 travel_db.attractons")
	finally:
		await async_engine.dispose()


if __name__ == "__main__":
	asyncio.run(main())
