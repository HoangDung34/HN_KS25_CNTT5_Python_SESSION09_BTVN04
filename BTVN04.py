

order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    try:
            choice = int(input("""
                ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
                1. Hiển thị danh sách đơn hàng
                2. Cập nhật danh sách đơn hàng
                3. Thống kê đơn hàng theo trạng thái
                4. Thoát chương trình
        """))
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    
    match choice:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống")
            else:
                print("Danh sách đơn hàng hiện tại:")

                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}")
        case 2:
            while True:
                choose = int(input("""
                    ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
                    1. Thêm đơn hàng mới
                    2. Sửa đơn hàng theo vị trí
                    3. Xóa đơn hàng theo vị trí
                    4. Quay lại menu chính
                """))

                match choose:
                    case 1:
                        order_id = input("Nhập mã đơn hàng: ").strip().upper()
                        order_status = input("Nhập trạng thái đơn hàng: ").strip().upper()

                        new_order = f"{order_id} - {order_status}"
                        order_list.append(new_order)

                        print(f"Danh sách đơn hàng sau khi thêm: {order_list}")
                    case 2:
                        position = int(input("Nhập vị trí cần sửa: "))

                        index = position - 1

                        if 0 <= index < len(order_list):
                            order_id = input("Nhập mã đơn hàng cần sửa: ").strip().upper()
                            order_status = input("Nhập trạng thái đơn hàng cần sửa: ").strip().upper()

                            order_list[index] = f"{order_id} - {order_status}"

                            print(f"đơn hàng sau khi sửa: {order_list}")
                        else:
                            print("Không tìm thấy đơn hàng!!!")
                    case 3:
                        position = int(input("Nhập vị trí cần xóa: "))

                        index = position - 1

                        if 0 <= index < len(order_list):
                            deleted_order = order_list.pop(index)

                            print(f"Đơn hàng xóa: {deleted_order}")
                        else:
                            print("Không tìm thấy đơn hàng")
                    case 4:
                        print("Quay lại menu chính !")
                        break
        case 3:
            count_pending = 0
            count_delivering = 0
            count_completed = 0
            count_cancelled = 0  

            for order in order_list:
                order_status = order.split(" - ")[1]

                if order_status == "PENDING":
                    count_pending += 1
                elif order_status == "DELIVERING":
                    count_delivering += 1
                elif order_status == "COMPLETED":
                    count_completed += 1
                elif order_status == "CANCELLED":
                    count_cancelled += 1
            print("==== THỐNG KÊ ĐƠN HÀNG ====")
            print(f"PENDING: {count_pending}")
            print(f"DELIVERING: {count_delivering}")
            print(f"COMPLETED: {count_completed}")
            print(f"CANCELLED: {count_cancelled}")

            print(f"Tổng số đơn hàng: {len(order_list)}")
        case 4:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ!!!")



