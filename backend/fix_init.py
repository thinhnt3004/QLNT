import os

# Danh sách các thư mục bắt buộc phải có __init__.py
folders = [
    "app",
    "app/api",
    "app/api/api_v1",
    "app/api/api_v1/auth",
    "app/models",
    "app/schemas",
    "app/core",
    "app/db",
    "app/api/api_v1/admin_phong", 
    "app/api/api_v1/admin_khach",
    "app/api/api_v1/admin_hop_dong",
]

print("--- ĐANG KIỂM TRA VÀ TẠO FILE __init__.py ---")

current_dir = os.getcwd()
print(f"Thư mục hiện tại: {current_dir}")

for folder in folders:
    # Tạo đường dẫn đầy đủ
    folder_path = os.path.join(current_dir, folder)
    
    # Kiểm tra xem thư mục có tồn tại không
    if not os.path.exists(folder_path):
        print(f"❌ CẢNH BÁO: Thư mục '{folder}' chưa tồn tại! Hãy kiểm tra lại tên thư mục.")
        continue
        
    # Đường dẫn đến file __init__.py
    init_file = os.path.join(folder_path, "__init__.py")
    
    # Nếu file chưa có -> Tạo mới
    if not os.path.exists(init_file):
        with open(init_file, "w") as f:
            pass # Tạo file rỗng
        print(f"✅ Đã tạo mới: {init_file}")
    else:
        print(f"👌 Đã có sẵn: {init_file}")

print("--- HOÀN TẤT ---")