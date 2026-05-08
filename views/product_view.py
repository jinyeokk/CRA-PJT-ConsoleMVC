from models.product import Product

_LINE = "─" * 50


class ProductView:
    """출력 담당 — 데이터를 어떻게 보여줄지만 결정 (비즈니스 로직 없음)"""

    def render_list(self, products: list[Product]) -> None:
        print(f"\n{_LINE}")
        print("  상품 목록")
        print(_LINE)
        if not products:
            print("  등록된 상품이 없습니다.")
        else:
            for product in products:
                print(f"  {product}")
        print(_LINE)

    def render_detail(self, product: Product) -> None:
        print(f"\n{_LINE}")
        print("  상품 상세")
        print(_LINE)
        print(f"  ID       : {product.id}")
        print(f"  이름     : {product.name}")
        print(f"  가격     : {product.price:,.0f}원")
        print(f"  재고     : {product.stock}개")
        print(f"  상태     : {'판매 중' if product.is_available() else '품절'}")
        print(f"  등록일   : {product.created_at.strftime('%Y-%m-%d %H:%M')}")
        print(_LINE)

    def render_success(self, message: str) -> None:
        print(f"\n  [OK] {message}")

    def render_error(self, message: str) -> None:
        print(f"\n  [오류] {message}")

    def render_menu(self) -> str:
        print(f"\n{_LINE}")
        print("  상품 관리 시스템")
        print(_LINE)
        print("  1. 상품 목록 보기")
        print("  2. 상품 상세 보기")
        print("  3. 상품 등록")
        print("  4. 상품 수정")
        print("  5. 상품 삭제")
        print("  6. 상품 구매 (재고 차감)")
        print("  0. 종료")
        print(_LINE)
        return input("  선택: ").strip()
