import os
os.environ.setdefault("PYTHONUTF8", "1")

from controllers.product_controller import ProductController
from repositories.product_repository import ProductRepository
from views.product_view import ProductView


def _get_int(prompt: str) -> int | None:
    try:
        return int(input(prompt).strip())
    except ValueError:
        return None


def _get_float(prompt: str) -> float | None:
    try:
        return float(input(prompt).strip())
    except ValueError:
        return None


def main() -> None:
    # 의존성 조립 — 외부(main)에서 주입, 각 계층은 서로를 직접 생성하지 않음
    repository = ProductRepository()
    view = ProductView()
    controller = ProductController(repository, view)

    # 샘플 데이터
    controller.create_product("노트북", 1_200_000, 10)
    controller.create_product("마우스", 35_000, 50)
    controller.create_product("키보드", 89_000, 0)

    while True:
        choice = view.render_menu()

        if choice == "0":
            print("\n  프로그램을 종료합니다.\n")
            break

        elif choice == "1":
            controller.list_products()

        elif choice == "2":
            pid = _get_int("  조회할 상품 ID: ")
            if pid:
                controller.show_product(pid)

        elif choice == "3":
            name = input("  상품명: ").strip()
            price = _get_float("  가격: ")
            stock = _get_int("  재고: ")
            if name and price is not None and stock is not None:
                controller.create_product(name, price, stock)

        elif choice == "4":
            pid = _get_int("  수정할 상품 ID: ")
            if pid:
                name = input("  새 상품명 (변경 없으면 엔터): ").strip() or None
                price_str = input("  새 가격 (변경 없으면 엔터): ").strip()
                stock_str = input("  새 재고 (변경 없으면 엔터): ").strip()
                price = float(price_str) if price_str else None
                stock = int(stock_str) if stock_str else None
                controller.update_product(pid, name, price, stock)

        elif choice == "5":
            pid = _get_int("  삭제할 상품 ID: ")
            if pid:
                controller.delete_product(pid)

        elif choice == "6":
            pid = _get_int("  구매할 상품 ID: ")
            qty = _get_int("  수량: ")
            if pid and qty:
                controller.purchase_product(pid, qty)

        else:
            view.render_error("올바른 메뉴 번호를 선택하세요.")


if __name__ == "__main__":
    main()
