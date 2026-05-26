current_shop = ""
current_product = ""
current_description = ""
current_category = ""
current_keywords = ""
current_coupons = ""  


while True:

    print("\n==================================================")
    print("HỆ THỐNG QUẢN LÝ & CHUẨN HÓA SẢN PHẨM SHOPEE")
    print("==================================================")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    print("--------------------------------------------------")

    menu_input = input("Vui lòng chọn chức năng (1-5): ").strip()

    if not menu_input.isdigit():
        print(" Lỗi: Lựa chọn không hợp lệ, phải là số nguyên!")
        continue

    choice = int(menu_input)

    if choice < 1 or choice > 5:
        print(" Lỗi: Vui lòng nhập số trong khoảng từ 1 đến 5.")
        continue

    if choice == 5:
        print("Thoát chương trình.")
        break

    if choice == 1:
        print("\n--- CHỨC NĂNG 1: NHẬP DỮ LIỆU & THỐNG KÊ ---")
        raw_shop = input("Nhập tên shop: ")
        raw_product = input("Nhập tên sản phẩm: ")
        raw_desc = input("Nhập mô tả sản phẩm: ")
        raw_category = input("Nhập danh mục sản phẩm: ")
        raw_keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

        if raw_shop.strip() == "":
            print(" Tên shop không được bỏ trống")
            continue

        if raw_desc.strip() == "":
            print(" Mô tả sản phẩm không được rỗng")
            continue

        current_shop = raw_shop.strip()
        current_product = raw_product.strip().title()
        current_description = raw_desc.strip()
 
        current_category = raw_category.strip().lower()
  
        current_keywords = raw_keywords.strip().replace(", ", ",").replace(",", ", ")

        if current_keywords == "":
            keyword_count = 0
        else:
            keyword_count = current_keywords.count(",") + 1

        print("\n BÁO CÁO THỐNG KÊ SẢN PHẨM:")
        print(f" Tên shop (Chuẩn hóa): {current_shop}")
        print(f" Tên sản phẩm (Chuẩn hóa Title): {current_product}")
        print(f" Mô tả sản phẩm (Chuẩn hóa): {current_description}")
        print(f" Độ dài mô tả sản phẩm: {len(current_description)} ký tự")
        print(f" Danh mục sản phẩm (Chữ thường): {current_category}")
        print(f" Danh sách từ khóa: {current_keywords}")
        print(f" Số lượng từ khóa tìm kiếm: {keyword_count}")
        print(f" Mô tả dạng chữ thường: {current_description.lower()}")
        print(f" Mô tả dạng chữ hoa: {current_description.upper()}")

    elif current_shop == "":
        print(" Cảnh báo: Vui lòng thực hiện Chức năng 1 để nhập dữ liệu sản phẩm trước!")
        continue

    elif choice == 2:
        print("\n--- CHỨC NĂNG 2: CHUẨN HÓA TÊN SHOP ---")
        print(f" Tên shop ban đầu: {current_shop}")
        
        shop_lower = current_shop.lower()
 
        shop_dash = shop_lower.replace(" ", "-")
        
        if not shop_dash.startswith("shop-"):
            standardized_shop = "shop-" + shop_dash
        else:
            standardized_shop = shop_dash
            
        print(f" Tên shop sau khi được chuẩn hóa: {standardized_shop}")

    elif choice == 3:
        print("\n--- CHỨC NĂNG 3: KIỂM TRA MÃ GIẢM GIÁ HỢP LỆ ---")
        coupon_input = input("Nhập một mã giảm giá cần kiểm tra: ").strip()

        is_valid = True
        error_msg = ""

        if len(coupon_input) == 0:
            is_valid = False
            error_msg = "Mã giảm giá không được rỗng."
      
        elif " " in coupon_input:
            is_valid = False
            error_msg = "Mã giảm giá không được chứa khoảng trắng."
      
        elif len(coupon_input) < 6 or len(coupon_input) > 12:
            is_valid = False
            error_msg = "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự."
 
        elif coupon_input != coupon_input.upper():
            is_valid = False
            error_msg = "Mã giảm giá phải được viết hoa toàn bộ."
        elif not coupon_input.startswith("SALE"):
            is_valid = False
            error_msg = "Mã giảm giá phải bắt đầu bằng chuỗi SALE."
       
        else:
            for i in range(len(coupon_input)):
                char = coupon_input[i]
                if not char.isalnum():
                    is_valid = False
                    error_msg = "Mã giảm giá chỉ được chứa chữ cái và chữ số."
                    break

        if is_valid:
            print("Mã giảm giá hợp lệ")
            if current_coupons == "":
                current_coupons = coupon_input
            else:
                current_coupons = current_coupons + ", " + coupon_input
            print(f" Danh sách mã giảm giá hiện tại: {current_coupons}")
        else:
            print(f" Không hợp lệ. Lý do: {error_msg}")

    elif choice == 4:
        print("\n--- CHỨC NĂNG 4: TÌM KIẾM & THAY THẾ TỪ KHÓA ---")
        print(f" Mô tả sản phẩm hiện tại: {current_description}")

        find_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")

        if find_keyword in current_description:
            occurrences = current_description.count(find_keyword)
            current_description = current_description.replace(find_keyword, replace_keyword)

            print(f" Số lần xuất hiện của từ khóa: {occurrences}")
            print(f" Mô tả sau khi thay thế: {current_description}")
        else:
            print(f" Thông báo: Không tìm thấy từ khóa {find_keyword} trong mô tả sản phẩm.")