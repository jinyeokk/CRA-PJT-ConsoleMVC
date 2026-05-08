from models.product import Product


class ProductRepository:
    """데이터 접근 계층 — 저장/조회/삭제만 담당 (비즈니스 로직 없음)"""

    def __init__(self) -> None:
        self._store: dict[int, Product] = {}
        self._next_id: int = 1

    def save(self, product: Product) -> Product:
        if product.id == 0:
            product.id = self._next_id
            self._next_id += 1
        self._store[product.id] = product
        return product

    def find_by_id(self, product_id: int) -> Product | None:
        return self._store.get(product_id)

    def find_all(self) -> list[Product]:
        return list(self._store.values())

    def delete(self, product_id: int) -> bool:
        if product_id not in self._store:
            return False
        del self._store[product_id]
        return True

    def exists(self, product_id: int) -> bool:
        return product_id in self._store
