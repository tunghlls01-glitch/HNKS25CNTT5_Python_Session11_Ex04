"""
- Input:
    choice (int) để nhập các lựa chọn menu
    product_id (str) để nhập mã sản phẩm
    quantity_buy (int) để nhập số lượng khách mua
    quantity_import (int) để nhập số lượng nhập thêm vào kho
- Output:
    hiển thị menu hệ thống vận hành cửa hàng Yody
    hiển thị danh sách sản phẩm hiện tại
    hiển thị trạng thái tồn kho của từng sản phẩm
    hiển thị số tiền khách cần thanh toán khi bán hàng
    hiển thị thông báo nhập kho thành công
    hiển thị báo cáo doanh thu cửa hàng
    hiển thị sản phẩm bán chạy nhất
    hiển thị thông báo lỗi khi sản phẩm không tồn tại
    hiển thị thông báo lỗi khi số lượng không hợp lệ
    hiển thị thông báo lỗi khi số lượng mua vượt tồn kho
    hiển thị thông báo khi nhập sai lựa chọn menu
    hiển thị thông báo thoát chương trình
- Phân tích:
    - các bước để làm và các phương thức để dùng:
        B1: khởi tạo product_list chứa danh sách sản phẩm
            - mỗi sản phẩm được lưu dưới dạng dictionary gồm:
                + product_id
                + product_name
                + price
                + quantity
                + sold
        B2: tạo menu bằng while True
            - giúp chương trình chạy liên tục cho đến khi chọn thoát
        B3: sử dụng match-case để xử lý từng chức năng menu
            3.1: hiển thị danh sách sản phẩm và cảnh báo tồn kho
                - kiểm tra danh sách có rỗng không bằng len()
                - nếu rỗng:
                    + thông báo danh sách sản phẩm hiện đang trống
                - nếu có dữ liệu:
                    + dùng for kết hợp enumerate() để hiển thị sản phẩm
                - xác định trạng thái tồn kho:
                    + quantity == 0:
                        "Hết hàng"
                    + quantity <= 5:
                        "Sắp hết hàng"
                    + quantity > 5:
                        "Còn hàng"
            3.2: bán sản phẩm cho khách hàng
                - nhập mã sản phẩm
                - dùng strip() để xóa khoảng trắng dư
                - dùng upper() để chuẩn hóa mã sản phẩm
                - nhập số lượng khách mua
                    + dùng int()
                    + kiểm tra số lượng > 0
                    + dùng try-except xử lý nhập sai dữ liệu
                - dùng for duyệt danh sách để tìm sản phẩm
                - nếu không tìm thấy:
                    + thông báo không tìm thấy sản phẩm cần bán
                - nếu tìm thấy:
                    + kiểm tra số lượng mua có vượt tồn kho không
                    + nếu vượt:
                        thông báo:
                        "Số lượng trong kho không đủ để bán"
                    + nếu hợp lệ:
                        quantity -= quantity_buy
                        sold += quantity_buy
                        tính tiền:
                        total_price = quantity_buy * price
                        hiển thị số tiền khách cần thanh toán
            3.3: nhập thêm hàng vào kho
                - nhập mã sản phẩm
                - dùng strip() và upper() để chuẩn hóa
                - nhập số lượng nhập thêm
                    + dùng int()
                    + kiểm tra > 0
                    + dùng try-except xử lý lỗi
                - dùng for tìm sản phẩm
                - nếu không tìm thấy:
                    + thông báo không tìm thấy sản phẩm cần nhập kho
                - nếu tìm thấy:
                    + quantity += quantity_import
                    + thông báo nhập kho thành công
            3.4: xem báo cáo doanh thu
                - kiểm tra tổng số lượng đã bán
                - nếu tất cả sản phẩm đều có sold = 0:
                    + hiển thị:
                      "Chưa có doanh thu phát sinh"
                - nếu có doanh thu:
                    + dùng for duyệt danh sách sản phẩm
                    + tính doanh thu từng sản phẩm:
                        revenue = price * sold
                    + cộng dồn doanh thu:
                        total_revenue += revenue
                    + hiển thị:
                        tên sản phẩm
                        số lượng đã bán
                        doanh thu
                    + tìm sản phẩm bán chạy nhất:
                        so sánh sold của các sản phẩm
                    + hiển thị:
                        tổng doanh thu
                        sản phẩm bán chạy nhất
            3.5: thoát chương trình
                - hiển thị:
                    "Thoát chương trình"
                - dùng break để kết thúc vòng lặp
            3.6: xử lý lựa chọn không hợp lệ
                - sử dụng case _
                - hiển thị:
                    "Lựa chọn không hợp lệ, vui lòng nhập lại!"
        B4: xử lý các edge cases
            - chuẩn hóa mã sản phẩm bằng:
                strip() + upper()
            - kiểm tra sản phẩm có tồn tại hay không
            - kiểm tra số lượng mua / nhập kho:
                + phải là số nguyên
                + phải lớn hơn 0
            - kiểm tra số lượng mua không vượt tồn kho
            - xử lý nhập sai menu bằng:
                try-except và case _
"""
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]
while True:
    print("""
    ===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
    1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
    2. Bán sản phẩm cho khách hàng
    3. Nhập thêm hàng vào kho
    4. Xem báo cáo doanh thu
    5. Thoát chương trình
    """)
    choice = input("Mời bạn nhập chức năng: ")
    match choice:
        case "1":
            print("Danh sách sản phẩm hiện tại:")
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                for index, value in enumerate(product_list, start= 1):
                    if value["quantity"] == 0:
                        status = "Hết hàng"
                    elif value["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    elif value["quantity"] > 5:
                        status = "Còn hàng"
                    print(f"{index}. Mã SP: {value["product_id"]} | Tên: {value["product_name"]} | Giá: {value["price"]} | Tồn kho: {value["quantity"]} | Đã bán: {value["sold"]} | Trạng thái: {status}")
        case "2":
            product_id = input("- Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            try:
                sold = int(input("Mời bạn nhập số lượng khách mua: "))
                if sold <= 0:
                    print("Số lượng mua không hợp lệ")
                    continue
            except:
                print("Bạn nhập sai định dạng rồi")
                continue
            flag = False
            for index, value in enumerate(product_list, start= 1):
                if product_id == value["product_id"]:
                    if sold > value["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                        flag = True
                        break
                    value["quantity"] -= sold
                    value["sold"] += sold
                    total_price = sold * value["price"]
                    print(f"Tiền khách cần thanh toán: {total_price}")
                    flag = True
                    break
            if not flag:
                print("Sản phẩm không tồn tại")
        case "3":
            product_id = input("Nhập mã sản phẩm cần thêm: ").strip().upper()
            try:
                quantity = int(input("Nhập số lượng cần thêm: "))
                if quantity <= 0:
                    print("Số lượng mua không hợp lệ")
                    continue
            except:
                print("Bạn nhập sai định dạng rồi")
                continue
            flag = False
            for index, value in enumerate(product_list):
                if product_id == value["product_id"]:
                    value["quantity"] += quantity
                    flag = True
                    break 
            if not flag:
                print("Mã sản phẩm không tồn tại")
        case "4":
            check_total = 0
            flag = False
            for index, value in enumerate(product_list):
                check_total += value["sold"]
                if check_total == 0:
                    print("Chưa có doanh thu phát sinh.")
                
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            total_revenue = 0
            max_product = product_list[0]
            for index, value in enumerate(product_list, start= 1):
                revenue = value["price"] * value["sold"]
                total_revenue += revenue
                print(f"{index}. {value["product_name"]} | Đã bán: {value["sold"]} | Doanh thu: {revenue}")
                if value["sold"] > max_product["sold"]:
                    max_product = value
            print(f"Tổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {max_product["product_name"]}")
        case "5": 
            print("Thoát chương trình.Sau đó dừng chương trình.")
            break
        case _:
            print("Không lựa chọn hợp lệ")