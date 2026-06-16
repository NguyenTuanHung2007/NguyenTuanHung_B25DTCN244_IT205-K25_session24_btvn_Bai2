class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        # Khởi tạo điểm thông qua setter để đảm bảo dữ liệu đầu vào chuẩn ngay từ đầu
        self.__points = 0 
        self.points = points 

    # 1. Getter: Cho phép đọc điểm từ bên ngoài
    @property
    def points(self):
        return self.__points

    # 2. Setter: Bộ lọc dữ liệu (Data Validation)
    @points.setter
    def points(self, value):
        # Kiểm tra: Phải là số nguyên và không được âm
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print(f"Giá trị '{value}' không hợp lệ! Dữ liệu điểm phải là số nguyên dương")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.points += amount # Sử dụng setter đã định nghĩa ở trên
        else:
            print("Số điểm cộng thêm không hợp lệ")

    # 3. Static Method: Hàm tiện ích độc lập
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

# --- KỊCH BẢN KIỂM CHỨNG HỆ THỐNG MỚI ---

# Tạo thẻ mới với 100 điểm
card1 = MemberCard("Le Van C", 100)

print(f"--- Thông tin ban đầu ---")
print(f"Khách hàng: {card1.customer_name} | Điểm: {card1.points}")

# 1. Thử gán điểm lỗi (Số âm)
print(f"\nGán điểm -50:")
card1.points = -50 

# 2. Thử gán điểm lỗi (Chuỗi)
print(f"Gán điểm 'một trăm':")
card1.points = "một trăm"

# Kiểm tra lại điểm sau các lần gán lỗi (Điểm vẫn phải là 100)
print(f"Điểm sau kiểm tra lỗi: {card1.points}")

# 3. Gọi hàm kiểm tra Voucher trực tiếp từ Class (Không cần object)
print(f"Kiểm tra hóa đơn 250k trực tiếp từ Class:")
result = MemberCard.is_eligible_for_voucher(250000)
print(f"Hóa đơn 250k có đủ điều kiện Voucher? {result}")

# 4. Kiểm tra hóa đơn 150k
result_2 = MemberCard.is_eligible_for_voucher(150000)
print(f"Hóa đơn 150k có đủ điều kiện Voucher? {result_2}")