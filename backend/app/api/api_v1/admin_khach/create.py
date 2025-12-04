from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.khach_thue import KhachThue
from app.models.tai_khoan import TaiKhoan
from app.schemas.khach_schema import KhachCreate, KhachResponse

router = APIRouter()

@router.post("/", response_model=KhachResponse)
def create_khach_thue(khach_in: KhachCreate, db: Session = Depends(get_db)):
    # 1. Kiểm tra trùng lặp Số điện thoại (Username)
    check_tk = db.query(TaiKhoan).filter(TaiKhoan.TenDangNhap == khach_in.SoDienThoai).first()
    if check_tk:
        raise HTTPException(status_code=400, detail="Số điện thoại này đã được đăng ký!")

    # 2. Kiểm tra trùng CCCD
    check_cccd = db.query(KhachThue).filter(KhachThue.CCCD == khach_in.CCCD).first()
    if check_cccd:
        raise HTTPException(status_code=400, detail="Số CCCD này đã tồn tại trong hệ thống!")

    try:
        # 3. Tạo Tài Khoản trước (Để lấy ID)
        new_tk = TaiKhoan(
            TenDangNhap=khach_in.SoDienThoai,
            MatKhau=khach_in.MatKhau, # Mật khẩu gửi từ Frontend
            VaiTro="KHACH",
            TrangThai=True
        )
        db.add(new_tk)
        db.flush() # Đẩy tạm vào DB để lấy MaTaiKhoan tự tăng

        # 4. Tạo Hồ Sơ Khách (Mapping đầy đủ các trường xịn sò)
        new_khach = KhachThue(
            MaTaiKhoan=new_tk.MaTaiKhoan,
            HoTen=khach_in.HoTen,
            CCCD=khach_in.CCCD,
            SoDienThoai=khach_in.SoDienThoai,
            Email=khach_in.Email,
            QueQuan=khach_in.QueQuan,
            GioiTinh=khach_in.GioiTinh,
            NgaySinh=khach_in.NgaySinh,
            NgayCapCCCD=khach_in.NgayCapCCCD,
            AnhChanDung=khach_in.AnhChanDung,
            AnhMatTruocCCCD=khach_in.AnhMatTruocCCCD,
            AnhMatSauCCCD=khach_in.AnhMatSauCCCD,
            GhiChu=khach_in.GhiChu
        )
        db.add(new_khach)
        
       
        db.commit()
        db.refresh(new_khach)
        return new_khach

    except Exception as e:
        db.rollback() # Nếu lỗi thì hoàn tác tất cả
        print(f"Lỗi tạo khách: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Lỗi hệ thống: {str(e)}")
    @router.post("/", response_model=KhachResponse)
    def create_khach_thue(khach_in: KhachCreate, db: Session = Depends(get_db)):
      
        check_tk = db.query(TaiKhoan).filter(TaiKhoan.TenDangNhap == khach_in.SoDienThoai).first()
        if check_tk:
            raise HTTPException(status_code=400, detail="Số điện thoại này đã được đăng ký tài khoản!")

       
        check_cccd = db.query(KhachThue).filter(KhachThue.CCCD == khach_in.CCCD).first()
        if check_cccd:
            raise HTTPException(status_code=400, detail="Số CCCD này đã tồn tại trong hệ thống!")

        try:
            
            new_tk = TaiKhoan(
                TenDangNhap=khach_in.SoDienThoai,
                MatKhau=khach_in.MatKhau, 
                VaiTro="KHACH",
                TrangThai=True
            )
            db.add(new_tk)
            db.flush() # Lấy MaTaiKhoan

            # 4. Tạo Hồ Sơ Khách (Mapping ĐẦY ĐỦ tất cả các trường)
            new_khach = KhachThue(
                MaTaiKhoan=new_tk.MaTaiKhoan,
                HoTen=khach_in.HoTen,
                CCCD=khach_in.CCCD,
                SoDienThoai=khach_in.SoDienThoai,
                Email=khach_in.Email,       # <-- Đã thêm
                QueQuan=khach_in.QueQuan,
                GioiTinh=khach_in.GioiTinh, # <-- Đã thêm
                
                # Các trường ngày tháng
                NgaySinh=khach_in.NgaySinh,
                NgayCapCCCD=khach_in.NgayCapCCCD, # <-- Đã thêm
                
                # Các trường ảnh
                AnhChanDung=khach_in.AnhChanDung,
                AnhMatTruocCCCD=khach_in.AnhMatTruocCCCD,
                AnhMatSauCCCD=khach_in.AnhMatSauCCCD,
                
                GhiChu=khach_in.GhiChu
            )
            db.add(new_khach)
            
            # 5. Chốt đơn
            db.commit()
            db.refresh(new_khach)
            return new_khach

        except Exception as e:
            db.rollback()
            print(f"Lỗi tạo khách: {str(e)}")
            # Trả về lỗi chi tiết để hiển thị lên Frontend
            raise HTTPException(status_code=500, detail=f"Lỗi Server: {str(e)}")