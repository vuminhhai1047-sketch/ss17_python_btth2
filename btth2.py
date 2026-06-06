product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {p_id:<10} | Tên: {name:<20} | Giá: {price:,.0f} VND | Rating: {rating}*"
    for item in product_list:
        parts = item.split("-")
        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu")
            continue
            
        p_price = parts[2]
        if p_price.isdigit():
            price_val = int(p_price)
        else:
            print(f"Bỏ qua sản phẩm {parts[0]} do giá tiền không hợp lệ")
            continue
            
        data = {
            "p_id": parts[0],
            "name": parts[1],
            "price": price_val,
            "rating": parts[3]
        }
        print(template.format_map(data))

def smart_sort():
    global product_list
    def get_sort_criteria(item):
        parts = item.split("-")
        rating = float(parts[3])
        price = int(parts[2])
        return (-rating, price)

    product_list.sort(key=get_sort_criteria)
    print("--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công. Cập nhật danh sách:")
    for i, item in enumerate(product_list, 1):
        print(f"{i}. {item}")

def calculate_total_value():
    total = 0
    for item in product_list:
        parts = item.split("-")
        if len(parts) == 4 and parts[2].isdigit():
            total += int(parts[2])
            
    print("--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND")

while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (không dùng thư viện)")
    print("4. Đóng hệ thống")
    print("================================================")
    
    choice = input("Chọn chức năng (1-4): ")
    
    if choice == "1":
        display_labels()
    elif choice == "2":
        smart_sort()
    elif choice == "3":
        calculate_total_value()
    elif choice == "4":
        print("Đóng hệ thống")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")