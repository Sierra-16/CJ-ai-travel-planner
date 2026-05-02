from pathlib import Path
import re

import pandas as pd


INPUT_FILE = Path(__file__).with_name("attractions.csv")
OUTPUT_FILE = Path(__file__).with_name("attractions_clean.csv")
NUMERIC_COLUMNS = {
	"score",
	"comment_count",
	"price",
	"latitude",
	"longitude",
	"heat_score",
}


def load_attractions_csv(file_path: Path = INPUT_FILE) -> pd.DataFrame:
	return pd.read_csv(file_path, encoding="utf-8-sig")


def normalize_text_value(value):
	if pd.isna(value):
		return "none"

	if isinstance(value, str):
		value = value.strip()
		return value if value else "none"

	return str(value).strip() if str(value).strip() else "none"


def normalize_is_free_value(value):
	if pd.isna(value):
		return "False"

	if isinstance(value, str):
		value = value.strip()
		return value if value else "False"

	return str(value).strip() if str(value).strip() else "False"


def normalize_price_type_value(value):
	if pd.isna(value):
		return "门票"

	if isinstance(value, str):
		value = value.strip()
		if not value or value == "门市价":
			return "门票"
		return value

	value = str(value).strip()
	if not value or value == "门市价":
		return "门票"

	return value


def normalize_distance_value(value):
	if pd.isna(value):
		return "未知"

	if isinstance(value, str):
		value = value.strip()
		if re.fullmatch(r"距市中心\d+(?:\.\d+)?km", value):
			return value
		return "未知"

	value = str(value).strip()
	if re.fullmatch(r"距市中心\d+(?:\.\d+)?km", value):
		return value

	return "未知"


def normalize_level_value(value):
	if pd.isna(value):
		return "0A"

	if isinstance(value, str):
		value = value.strip()
		return value if value else "0A"

	value = str(value).strip()
	return value if value else "0A"


def clean_attractions(df: pd.DataFrame) -> pd.DataFrame:
	cleaned_df = df.copy()

	cleaned_df.columns = [column.strip() for column in cleaned_df.columns]

	if "open_status" in cleaned_df.columns:
		cleaned_df = cleaned_df.drop(columns=["open_status"])

	for column in cleaned_df.columns:
		if column == "is_free":
			cleaned_df[column] = cleaned_df[column].map(normalize_is_free_value)
			continue

		if column == "price_type":
			cleaned_df[column] = cleaned_df[column].map(normalize_price_type_value)
			continue

		if column == "distance":
			cleaned_df[column] = cleaned_df[column].map(normalize_distance_value)
			continue

		if column == "level":
			cleaned_df[column] = cleaned_df[column].map(normalize_level_value)
			continue

		if column in NUMERIC_COLUMNS:
			cleaned_df[column] = pd.to_numeric(cleaned_df[column], errors="coerce").fillna(0.0)
		else:
			cleaned_df[column] = cleaned_df[column].map(normalize_text_value)

	if "zone" in cleaned_df.columns and "district" in cleaned_df.columns:
		zone_is_empty = cleaned_df["zone"].isna() | (cleaned_df["zone"] == "none")
		cleaned_df.loc[zone_is_empty, "zone"] = cleaned_df.loc[zone_is_empty, "district"]

	if "poi_id" in cleaned_df.columns:
		cleaned_df["poi_id"] = cleaned_df["poi_id"].astype("string").str.strip()

	if "province_name" in cleaned_df.columns:
		cleaned_df["province_name"] = cleaned_df["province_name"].astype("string").str.strip()

	cleaned_df = cleaned_df.drop_duplicates(subset=[column for column in ["province_name", "poi_id"] if column in cleaned_df.columns])
	cleaned_df = cleaned_df.reset_index(drop=True)

	return cleaned_df


def save_attractions_csv(df: pd.DataFrame, file_path: Path = OUTPUT_FILE) -> None:
	df.to_csv(file_path, index=False, encoding="utf-8-sig")


def process_attractions_csv(
	input_file: Path = INPUT_FILE,
	output_file: Path = OUTPUT_FILE,
) -> pd.DataFrame:
	source_df = load_attractions_csv(input_file)
	cleaned_df = clean_attractions(source_df)
	save_attractions_csv(cleaned_df, output_file)
	return cleaned_df


if __name__ == "__main__":
	result_df = process_attractions_csv()
	print(f"处理完成，共 {len(result_df)} 条，输出到 {OUTPUT_FILE}")