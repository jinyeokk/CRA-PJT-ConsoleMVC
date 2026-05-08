from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Product:
    """상품 도메인 모델 — 순수 데이터 구조와 비즈니스 규칙만 담당"""

    name: str
    price: float
    stock: int
    id: int = field(default=0)
    created_at: datetime = field(default_factory=datetime.now)

    # ---------- 비즈니스 규칙 ----------

    def is_available(self) -> bool:
        return self.stock > 0

    def apply_discount(self, percent: float) -> float:
        if not (0 < percent < 100):
            raise ValueError("할인율은 0~100 사이여야 합니다.")
        return round(self.price * (1 - percent / 100), 2)

    def reduce_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("수량은 1 이상이어야 합니다.")
        if quantity > self.stock:
            raise ValueError("재고가 부족합니다.")
        self.stock -= quantity

    # ---------- 표현 ----------

    def __str__(self) -> str:
        status = "재고 있음" if self.is_available() else "품절"
        return f"[{self.id}] {self.name} | {self.price:,.0f}원 | {status} ({self.stock}개)"
