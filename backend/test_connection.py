# File: backend/test_connection.py
from app.db.session import SessionLocal
from app.models.tai_khoan import TaiKhoan
from sqlalchemy import text

def test_connection():
    db = SessionLocal()
    try:
        # 1. Test kết nối cơ bản
        print("--- Đang thử kết nối... ---")
        result = db.execute(text("SELECT @@VERSION")).fetchone()
        print(f"✅ Kết nối thành công! SQL Server Version: {result[0][:50]}...")
        
        # 2. Test lấy dữ liệu bảng TaiKhoan
        print("--- Đang thử lấy danh sách Admin... ---")
        users = db.query(TaiKhoan).all()
        for user in users:
            # SỬA DÒNG NÀY: Bỏ HoTenHienThi, chỉ in các trường có thật
            print(f"👤 User: {user.TenDangNhap} | Role: {user.VaiTro} | ID: {user.MaTaiKhoan}")
            
    except Exception as e:
        print("❌ LỖI KẾT NỐI:")
        print(e)
    finally:
        db.close()

if __name__ == "__main__":
    test_connection()