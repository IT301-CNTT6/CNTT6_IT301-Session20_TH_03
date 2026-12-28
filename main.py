"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim. Chạy: python main.py"""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def filter_menu(catalog):
    """Menu phụ lọc giá: 1 trong khoảng, 2 dưới mức giá, 3 từ mức giá trở lên, 4 quay lại."""
    """ Menu phụ lọc """
    while True:
        print('1. Trong khoảng')
        print('2. Dưới mức giá')
        print('3.Từ mức giá trở lên')
        print('4. Quay lại')

        choice = input('Nhập lựa chọn từ 1 - 4').strip()
        if choice == '1':
            try:
                low = check_price(input('Giá từ: '))
                hight = check_price(input('Giá đến: '))
                rows = in_range(catalog, low, hight)
                show_rows(rows)
            except ValueError as e:
                print('Loi;', e)

        elif choice == '2':
            try:
                price = check_price(input('Giá: '))
                rows = in_range(catalog, price)
                show_rows(rows)
            except ValueError as e:
                print('Loi;',e) 


        elif choice == '3':
            try:
                price = check_price(input("Giá: "))
                rows  = in_range(catalog, price)
                show_rows(rows)
            except ValueError as e:
                print('Loi;', e)  

        elif choice == '4':
            return

        else:
            print("Lỗi: Lựa chọn không hợp lệ!")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    """ Vòng lặp menu chính """
    catalog = make_catalog()

    codes = {product[1] for product in catalog}
    #Tạo tập mã sản phẩm đã tồn tại
    while True:
        show_menu()
        choice = input("Chọn chức năng từ 1 - 5: ").strip()

        if choice == "1":
            show_rows(catalog)
        elif choice == "2":
            filter_menu(catalog)
        elif choice == "3":
            try:
                budget = check_price(input("Ngân sách: "))
                affordable, over_budget = suggest(catalog, budget)

                print("Vừa túi tiền nhất:")
                show_rows([affordable] if affordable else [])

                print("Rẻ nhất vượt ngân sách:")
                show_rows([over_budget] if over_budget else [])

            except ValueError as e:
                print("Lỗi:", e)

        elif choice == "4":
            try:
                price_text = input("Giá: ")
                code = input("Mã sản phẩm: ").strip()
                name = input("Tên sản phẩm: ").strip()

                product, index = add_product(
                    catalog, codes, price_text, code, name
                )

                print("Đã thêm %s ở vị trí %d" % (product[1], index + 1))

            except ValueError as e:
                print("Lỗi:", e)
        elif choice == "5":
                break

        else:
                print("Lỗi: Lựa chọn phải từ 1 đến 5")


if __name__ == "__main__":
    main()