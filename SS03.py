available_seats = 50
flight_revenue = 0.0

BASE_PRICE = 2000.0
MAX_SEATS = 50


def menu():
    print(
'''
============= SKYBOOKING SYSTEM =============
Chuyến bay: VN2026 | Khởi hành: Hà Nội
1. Đặt vé máy bay
2. Hủy vé & Hoàn tiền
3. Xem tình trạng chuyến bay
4. Đóng hệ thống
=============================================
'''
    )


def calculate_ticket_cost(ticket_quantity, ticket_class):
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_quantity * ticket_price
    service_fee = subtotal * 0.05

    total_price = subtotal + service_fee

    return total_price


def book_ticket(ticket_quantity, ticket_class, total_price):
    global available_seats
    global flight_revenue

    if ticket_quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống."
        )
        return

    available_seats -= ticket_quantity
    flight_revenue += total_price

    ticket_price = BASE_PRICE

    if ticket_class == 2:
        ticket_price *= 1.5

    subtotal = ticket_quantity * ticket_price
    service_fee = subtotal * 0.05

    class_name = "Economy"

    if ticket_class == 2:
        class_name = "Business"

    print("-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {ticket_quantity} | Hạng: {class_name}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Phí dịch vụ (5%): ${service_fee}")
    print(f"Tổng thanh toán: ${total_price}")

    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def refund_ticket(ticket_quantity):
    global available_seats
    global flight_revenue

    if available_seats + ticket_quantity > MAX_SEATS:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0

    refund_amount = ticket_quantity * BASE_PRICE * 0.8

    available_seats += ticket_quantity
    flight_revenue -= refund_amount

    return refund_amount


def display_flight_status():
    """
    Hiển thị báo cáo tình trạng chuyến bay hiện tại.

    Bao gồm:
    - Sức chứa tối đa
    - Ghế đã đặt
    - Ghế trống
    - Tổng doanh thu
    """

    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(
        f"Tổng doanh thu hiện tại: ${flight_revenue}"
    )


def main():

    while True:

        menu()

        choice = input(
            "Chọn chức năng (1-4): "
        )

        match choice:

            case "1":
                print("\n--- ĐẶT VÉ MÁY BAY ---")
                while True:
                    try:
                        ticket_quantity = int(
                            input("Nhập số lượng vé: ")
                        )

                        if ticket_quantity <= 0:
                            print("Số lượng vé phải lớn hơn 0.")
                            continue
                        else:
                            break

                    except ValueError:
                        print("Không được nhập chữ hoặc ký tự đặc biệt.")
                        
                while True:

                    try:
                        ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))

                        if ticket_class not in [1, 2]:
                            print("Hạng vé chỉ được chọn 1 hoặc 2.")
                            continue
                        else:
                            break

                    except ValueError:
                        print("Không được nhập chữ hoặc ký tự đặc biệt.")

                total_price = calculate_ticket_cost(ticket_quantity,ticket_class)

                book_ticket(ticket_quantity,ticket_class,total_price)

            case "2":

                print("\n--- HỦY VÉ & HOÀN TIỀN ---")

                while True:

                    try:
                        ticket_quantity = int(input("Nhập số lượng vé muốn hủy: "))

                        if ticket_quantity <= 0:
                            print("Số lượng vé phải lớn hơn 0.")
                            continue
                        else:
                            break
                    except ValueError:
                        print("Không được nhập chữ hoặc ký tự đặc biệt.")

                refund_amount = refund_ticket(ticket_quantity)

                if refund_amount > 0:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount}")
                    print(f"Ghế trống hiện tại: {available_seats}")

            case "3":
                display_flight_status()

            case "4":
                print("Thoát !")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")


main()