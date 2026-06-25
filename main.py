# ==========================================
# 1. CLASS PRODUCT (MÔ TẢ SẢN PHẨM)
# ==========================================
class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        
        # Không nhập từ bàn phím, tự động cập nhật qua phương thức
        self.total_revenue = 0.0
        self.revenue_type = "Thấp"
        
        # Tự động tính toán khi khởi tạo
        self.update_financials()

    def calculate_revenue(self):
        """Tính và cập nhật tổng doanh thu (Đảm bảo >= 0)"""
        revenue = (self.price * self.quantity_sold) - self.discount
        self.total_revenue = max(0.0, revenue)

    def classify_revenue(self):
        """Phân loại doanh thu dựa trên tổng doanh thu hiện tại"""
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"

    def update_financials(self):
        """Cập nhật đồng bộ cả doanh thu và phân loại doanh thu"""
        self.calculate_revenue()
        self.classify_revenue()


# ==========================================
# 2. CLASS PRODUCTMANAGER (QUẢN LÝ DANH SÁCH)
# ==========================================
class ProductManager:
    def __init__(self):
        self.products = []  # Quản lý bằng list object theo yêu cầu

    def is_id_exists(self, product_id):
        """Kiểm tra mã sản phẩm có trùng lặp không"""
        return any(p.id.lower() == product_id.lower() for p in self.products)

    def add_product(self, product):
        """Thêm sản phẩm mới vào danh sách"""
        self.products.append(product)
        print("-> Thêm sản phẩm thành công.")

    def show_all(self):
        """Hiển thị danh sách sản phẩm dạng bảng"""
        if not self.products:
            print("\nDanh sách sản phẩm đang rỗng!")
            return

        print("\n" + "="*115)
        print(f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Giá bán':<12} | {'SL bán':<8} | {'Giảm giá':<12} | {'Tổng doanh thu':<15} | {'Loại DT'}")
        print("-" * 115)
        for p in self.products:
            print(f"{p.id:<10} | {p.name:<25} | {p.price:<12:,.0f} | {p.quantity_sold:<8} | {p.discount:<12:,.0f} | {p.total_revenue:<15:,.0f} | {p.revenue_type}")
        print("="*115)

    def find_by_id(self, product_id):
        """Tìm kiếm sản phẩm chính xác theo mã (Hàm bổ trợ)"""
        for p in self.products:
            if p.id.lower() == product_id.lower():
                return p
        return None

    def update_product(self, product_id, new_price, new_quantity, new_discount):
        """Cập nhật thông tin sản phẩm và tính toán lại tài chính"""
        product = self.find_by_id(product_id)
        if product:
            product.price = new_price
            product.quantity_sold = new_quantity
            product.discount = new_discount
            product.update_financials()  # Đóng gói tính toán lại
            print("-> Cập nhật sản phẩm thành công!")
            return True
        print("Không tìm thấy sản phẩm cần cập nhật!")
        return False

    def delete_product(self, product_id):
        """Xóa sản phẩm sau khi đã xác nhận bên ngoài"""
        product = self.find_by_id(product_id)
        if product:
            self.products.remove(product)
            print("-> Xóa sản phẩm thành công!")
            return True
        print("Không tìm thấy sản phẩm cần xóa!")
        return False

    def search_product(self, keyword):
        """Tìm kiếm gần đúng và không phân biệt hoa thường theo tên"""
        results = [p for p in self.products if keyword.lower() in p.name.lower()]
        if not results:
            print("Không tìm thấy sản phẩm phù hợp!")
            return

        print(f"\n--- KẾT QUẢ TÌM KIẾM CHO TỪ KHÓA '{keyword}' ---")
        print(f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Giá bán':<12} | {'Tổng doanh thu':<15} | {'Loại DT'}")
        print("-" * 75)
        for p in results:
            print(f"{p.id:<10} | {p.name:<25} | {p.price:<12:,.0f} | {p.total_revenue:<15:,.0f} | {p.revenue_type}")


# ==========================================
# 3. CÁC HÀM VALIDATE DỮ LIỆU ĐẦU VÀO (CLEAN CODE)
# ==========================================
def get_non_empty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Lỗi: Dữ liệu không được để trống!")

def get_valid_number(prompt, is_float=True, min_val=0, max_val=None):
    while True:
        try:
            val_str = input(prompt).strip()
            val = float(val_str) if is_float else int(val_str)
            
            if val < min_val:
                print(f"Lỗi: Giá trị phải lớn hơn hoặc bằng {min_val}!")
                continue
            if max_val is not None and val > max_val:
                print(f"Lỗi: Giá trị tối đa được phép là {max_val:,}!")
                continue
            return val
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ (không chứa ký tự chữ hoặc ký hiệu lỗi)!")

def display_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Tìm kiếm sản phẩm")
    print("6. Thoát")
    print("=====================================")


# ==========================================
# 4. CHƯƠNG TRÌNH CHÍNH (MAIN LOGIC)
# ==========================================
def main():
    manager = ProductManager()

    # Nạp dữ liệu mẫu ban đầu để kiểm tra hệ thống
    manager.add_product(Product("SP001", "Laptop Dell", 15000000, 3, 2000000))
    manager.add_product(Product("SP002", "Chuột Logitech", 350000, 20, 500000))
    manager.add_product(Product("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000))
    manager.add_product(Product("SP004", "Màn hình Samsung", 4500000, 5, 0))
    manager.add_product(Product("SP005", "Tai nghe Sony", 2500000, 1, 0))

    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            manager.show_all()

        elif choice == "2":
            print("\n--- THÊM SẢN PHẨM MỚI ---")
            while True:
                product_id = get_non_empty_string("Nhập mã sản phẩm: ")
                if manager.is_id_exists(product_id):
                    print("Lỗi: Mã sản phẩm này đã tồn tại! Vui lòng dùng mã khác.")
                else:
                    break
                    
            name = get_non_empty_string("Nhập tên sản phẩm: ")
            price = get_valid_number("Nhập giá bán: ", is_float=True, min_val=0)
            quantity = get_valid_number("Nhập số lượng đã bán (0 - 10,000): ", is_float=False, min_val=0, max_val=10000)
            discount = get_valid_number("Nhập giảm giá: ", is_float=True, min_val=0)

            new_product = Product(product_id, name, price, quantity, discount)
            manager.add_product(new_product)

        elif choice == "3":
            print("\n--- CẬP NHẬT SẢN PHẨM ---")
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
            product = manager.find_by_id(product_id)
            
            if product:
                print(f"Đang cập nhật sản phẩm: {product.name}")
                new_price = get_valid_number("Nhập giá bán mới: ", is_float=True, min_val=0)
                new_quantity = get_valid_number("Nhập số lượng bán mới (0 - 10,000): ", is_float=False, min_val=0, max_val=10000)
                new_discount = get_valid_number("Nhập giảm giá mới: ", is_float=True, min_val=0)
                
                manager.update_product(product_id, new_price, new_quantity, new_discount)
            else:
                print("Không tìm thấy sản phẩm cần cập nhật!")

        elif choice == "4":
            print("\n--- XÓA SẢN PHẨM ---")
            product_id = input("Nhập mã sản phẩm cần xóa: ").strip()
            product = manager.find_by_id(product_id)
            
            if product:
                confirm = input(f"Bạn có chắc muốn xóa sản phẩm '{product.name}' không? (Y/N): ").strip().lower()
                if confirm == 'y':
                    manager.delete_product(product_id)
                elif confirm == 'n':
                    print("Đã hủy thao tác xóa!")
                else:
                    print("Lựa chọn xác nhận không hợp lệ. Đã hủy thao tác!")
            else:
                print("Không tìm thấy sản phẩm cần xóa!")

        elif choice == "5":
            print("\n--- TÌM KIẾM SẢN PHẨM ---")
            keyword = get_non_empty_string("Nhập từ khóa tìm kiếm theo tên: ")
            manager.search_product(keyword)

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 6.")

if __name__ == "__main__":
    main()