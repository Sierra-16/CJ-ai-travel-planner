from sqlalchemy import Float, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
	pass

class Attraction(Base):
	__tablename__ = "attractons"
	__table_args__ = (
		UniqueConstraint("province_name", "poi_id", name="uq_attractons_province_poi"),
	)
	id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
	province_name: Mapped[str] = mapped_column(String(50), nullable=False, comment="省份名称")
	poi_id: Mapped[str] = mapped_column(String(64), nullable=False, comment="景点ID")
	name: Mapped[str] = mapped_column(String(255), nullable=False, comment="景点名称")
	district: Mapped[str] = mapped_column(String(100), nullable=False, comment="区县")
	zone: Mapped[str] = mapped_column(String(100), nullable=False, comment="商圈/区域")
	level: Mapped[str] = mapped_column(String(20), nullable=False, comment="景点等级")
	score: Mapped[float] = mapped_column(Float, nullable=False, default=0.0, comment="评分")
	comment_count: Mapped[float] = mapped_column(Float, nullable=False, default=0.0, comment="点评数")
	price: Mapped[float] = mapped_column(Float, nullable=False, default=0.0, comment="价格")
	price_type: Mapped[str] = mapped_column(String(50), nullable=False, comment="价格类型")
	is_free: Mapped[str] = mapped_column(String(20), nullable=False, comment="是否免费")
	cover_image: Mapped[str] = mapped_column(Text, nullable=False, comment="封面图片")
	detail_url: Mapped[str] = mapped_column(Text, nullable=False, comment="详情链接")
	tags: Mapped[str] = mapped_column(Text, nullable=False, comment="标签")
	features: Mapped[str] = mapped_column(Text, nullable=False, comment="特色")
	distance: Mapped[str] = mapped_column(String(50), nullable=False, comment="距离")
	latitude: Mapped[float] = mapped_column(Float, nullable=False, default=0.0, comment="纬度")
	longitude: Mapped[float] = mapped_column(Float, nullable=False, default=0.0, comment="经度")
	heat_score: Mapped[float] = mapped_column(Float, nullable=False, default=0.0, comment="热度")