from models.product import Product
from repositories.product_repository import ProductRepository
from views.product_view import ProductView


class ProductController:
    """요청 처리 & 흐름 제어 — Model과 View를 연결하되 직접 출력하지 않음"""

    def __init__(self, repository: ProductRepository, view: ProductView) -> None:
        self._repo = repository
        self._view = view

    # ---------- 목록 조회 ----------

    def list_products(self) -> None:
        products = self._repo.find_all()
        self._view.render_list(products)

    # ---------- 단건 조회 ----------

    def show_product(self, product_id: int) -> None:
        product = self._repo.find_by_id(product_id)
        if product is None:
            self._view.render_error(f"ID {product_id} 상품을 찾을 수 없습니다.")
            return
        self._view.render_detail(product)

    # ---------- 생성 ----------

    def create_product(self, name: str, price: float, stock: int) -> None:
        try:
            product = Product(name=name, price=price, stock=stock)
            saved = self._repo.save(product)
            self._view.render_success(f"상품 '{saved.name}' 이(가) 등록되었습니다. (ID: {saved.id})")
        except ValueError as e:
            self._view.render_error(str(e))

    # ---------- 수정 ----------

    def update_product(self, product_id: int, name: str | None, price: float | None, stock: int | None) -> None:
        product = self._repo.find_by_id(product_id)
        if product is None:
            self._view.render_error(f"ID {product_id} 상품을 찾을 수 없습니다.")
            return

        if name is not None:
            product.name = name
        if price is not None:
            product.price = price
        if stock is not None:
            product.stock = stock

        self._repo.save(product)
        self._view.render_success(f"ID {product_id} 상품이 수정되었습니다.")

    # ---------- 삭제 ----------

    def delete_product(self, product_id: int) -> None:
        deleted = self._repo.delete(product_id)
        if deleted:
            self._view.render_success(f"ID {product_id} 상품이 삭제되었습니다.")
        else:
            self._view.render_error(f"ID {product_id} 상품을 찾을 수 없습니다.")

    # ---------- 재고 차감 ----------

    def purchase_product(self, product_id: int, quantity: int) -> None:
        product = self._repo.find_by_id(product_id)
        if product is None:
            self._view.render_error(f"ID {product_id} 상품을 찾을 수 없습니다.")
            return
        try:
            product.reduce_stock(quantity)
            self._repo.save(product)
            self._view.render_success(f"'{product.name}' {quantity}개 구매 완료. 남은 재고: {product.stock}개")
        except ValueError as e:
            self._view.render_error(str(e))
