import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def parse_product(product_str):
    parts = product_str.split("-")
    if len(parts) != 4:
        prod_id = parts[0] if len(parts) > 0 else "UNKNOWN"
        raise IndexError(f"Bỏ qua sản phẩm {prod_id} do sai cấu trúc dữ liệu")
        
    prod_id, name, price_str, rating_str = parts
    
    if not price_str.isdigit():
        raise ValueError(f"Lỗi: Giá tiền sản phẩm {prod_id} chứa ký tự không hợp lệ!")
        
    try:
        price = int(price_str)
        rating = float(rating_str)
    except ValueError:
        raise ValueError(f"Lỗi: Định dạng dữ liệu số của sản phẩm {prod_id} khong hop le!")
        
    return {"id": prod_id, "name": name, "price": price, "rating": rating}

def display_labels(products):
    print("\n--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {id:<10} | Tên: {name:<23} | Giá: {formatted_price} VND | Rating: {rating}*"
    
    for item in products:
        try:
            prod_data = parse_product(item)
            prod_data["formatted_price"] = f"{prod_data['price']:,}"
            print(template.format_map(prod_data))
        except (IndexError, ValueError) as e:
            print(e)

def sort_products_smart(products):
    print("--- SẮP XẾP SẢN PHẨM ---")
    try:
        products.sort(key=lambda item: (
            -float(item.split("-")[3]), 
            int(item.split("-")[2]) if item.split("-")[2].isdigit() else 0
        ))
        print("Đã sắp xếp thành công! Cập nhật danh sách:")
        for index, item in enumerate(products, start=1):
            print(f"{index}. {item}")
    except IndexError:
        print("Lỗi: Hệ thống không thể sắp xếp do có sản phẩm sai cấu trúc dữ liệu!")
    except ValueError:
        print("Lỗi: Hệ thống không thể sắp xếp do dữ liệu số bị sai định dạng!")

def calculate_inventory_value(products):
    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    prices = []
    
    for item in products:
        try:
            prod_data = parse_product(item)
            prices.append(prod_data["price"])
        except (IndexError, ValueError) as e:
            print(e)
            
    if not prices:
        print("Không có sản phẩm hợp lệ nào trong kho để tính tổng giá trị")
        return
        
    total_value = functools.reduce(lambda acc, current: acc + current, prices)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND")

while True:
    print("============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (reduce)")
    print("4. Đóng hệ thống")
    
    choice = input("Chọn chức năng (1-4): ").strip()
    
    match choice:
        case "1":
            display_labels(product_list)
        case "2":
            sort_products_smart(product_list)
        case "3":
            calculate_inventory_value(product_list)
        case "4":
            print("Hệ thống đang đóng. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")