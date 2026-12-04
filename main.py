"""Chương trình menu dòng lệnh tiền điện tổ dân phố."""

from tien_dien import (
    TIERS, bill, breakdown, find_customer, make_customers, money,
    top_user, total_bill, update_reading, usage,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def view_menu(customers):
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        for customer in customers:
            kwh = usage(customer)
            print(f"{customer[0]} | {customer[1]} | {kwh} kWh | {money(bill(kwh, TIERS))}")

    elif choice == "2":
        customer = find_customer(customers, input("Mã khách hàng: "))
        rows = breakdown(usage(customer), TIERS)
        if not rows:
            print("Tháng này không dùng điện.")
        for level, used, charge in rows:
            print(f"Bậc {level}: {used} kWh = {money(charge)}")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    customers = make_customers()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                view_menu(customers)

            elif choice == "2":
                code = input("Mã khách hàng: ")
                reading_text = input("Chỉ số mới: ")
                customer = update_reading(customers, code, reading_text)
                kwh = usage(customer)
                print(f"Đã ghi {customer[0]}: {kwh} kWh, {money(bill(kwh, TIERS))}.")

            elif choice == "3":
                print(f"Tổng tiền điện cả tổ: {money(total_bill(customers, TIERS))}")

            elif choice == "4":
                customer = top_user(customers)
                if customer is None:
                    print("Chưa có hộ nào.")
                else:
                    print(f"Dùng nhiều nhất: {customer[0]} - {customer[1]} ({usage(customer)} kWh)")

            elif choice == "5":
                print("Đã chốt sổ ghi điện. Tạm biệt!")
                return

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()