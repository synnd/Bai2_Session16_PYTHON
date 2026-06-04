# 1. Lỗi append("Oresol") làm đổi cả danh sách gốc:
# Nguyên nhân: Phép gán new_prescription = old_prescription không tạo ra danh sách mới .
# Sửa danh sách này sẽ làm thay đổi danh sách kia.
# 2 . Cách sao chép (copy) List độc lập:
# Cách 1: Dùng phương thức .copy() => new_list = old_list.copy()
# Cách 2: Dùng kỹ thuật Slicing =>  new_list = old_list[:]

# 3. Lỗi hàm .replace() không có tác dụng:
# Nguyên nhân: Kiểu chuỗi (String) trong Python là bất biến.
# Hàm .replace() tạo ra một chuỗi mới chứ không sửa trực tiếp trên chuỗi cũ

# 4. Cú pháp sửa lại cho đúng:
# Cần dùng toán tử gán = để đè dữ liệu mới vào vị trí index 0:

# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    # Dùng .copy() để tạo bản sao độc lập
    new_prescription = old_prescription.copy()
    
    # Gán ngược giá trị sau khi replace vào index 0 
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    new_prescription.append("Oresol")
    
    return new_prescription
    
today_prescription = update_prescription(yesterday_prescription)

# Kết quả hiển thị trên Console
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)