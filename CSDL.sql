use QuanLyNhaTroDB

-- 1. TÀI KHOẢN
CREATE TABLE TaiKhoan (
    MaTaiKhoan INT IDENTITY(1,1) PRIMARY KEY,
    TenDangNhap NVARCHAR(50) NOT NULL UNIQUE, 
    MatKhau NVARCHAR(50) NOT NULL, -- Lưu pass thường
    Email NVARCHAR(100),
    HoTenHienThi NVARCHAR(100),
    VaiTro NVARCHAR(20) NOT NULL CHECK (VaiTro IN ('ADMIN', 'KHACH')), 
    TrangThai BIT DEFAULT 1,
    NgayTao DATETIME DEFAULT GETDATE()
);

-- 2. KHÁCH THUÊ
CREATE TABLE KhachThue (
    MaKhach INT IDENTITY(1,1) PRIMARY KEY,
    MaTaiKhoan INT UNIQUE FOREIGN KEY REFERENCES TaiKhoan(MaTaiKhoan),
    HoTen NVARCHAR(100) NOT NULL,
    CCCD NVARCHAR(20) UNIQUE NOT NULL,
    SoDienThoai NVARCHAR(15),
    QueQuan NVARCHAR(200)
);

-- 3. LOẠI PHÒNG
CREATE TABLE LoaiPhong (
    MaLoaiPhong INT IDENTITY(1,1) PRIMARY KEY,
    TenLoai NVARCHAR(50) NOT NULL, 
    GiaNiemYet DECIMAL(18, 0) NOT NULL
);

-- 4. PHÒNG
CREATE TABLE Phong (
    MaPhong INT IDENTITY(1,1) PRIMARY KEY,
    SoPhong NVARCHAR(20) NOT NULL UNIQUE, 
    Tang INT NOT NULL,
    TrangThai NVARCHAR(20) DEFAULT 'TRONG', 
    MaLoaiPhong INT FOREIGN KEY REFERENCES LoaiPhong(MaLoaiPhong)
);

-- 5. HỢP ĐỒNG
CREATE TABLE HopDong (
    MaHopDong INT IDENTITY(1,1) PRIMARY KEY,
    MaPhong INT FOREIGN KEY REFERENCES Phong(MaPhong),
    MaKhach INT FOREIGN KEY REFERENCES KhachThue(MaKhach),
    MaNguoiTao INT FOREIGN KEY REFERENCES TaiKhoan(MaTaiKhoan),
    
    SoNguoiO INT DEFAULT 1,
    GiaThueChot DECIMAL(18, 0) NOT NULL,
    TienCoc DECIMAL(18, 0) DEFAULT 0, -- Tiền cọc
    
    NgayBatDau DATE NOT NULL,
    NgayKetThuc DATE,
    TrangThai NVARCHAR(20) DEFAULT 'DANG_HOAT_DONG'
);

-- 6. DỊCH VỤ
CREATE TABLE DichVu (
    MaDichVu INT IDENTITY(1,1) PRIMARY KEY,
    TenDichVu NVARCHAR(50) NOT NULL,
    DonViTinh NVARCHAR(20) NOT NULL, 
    DonGia DECIMAL(18, 0) NOT NULL
);

-- 7. ĐĂNG KÝ DỊCH VỤ
CREATE TABLE DangKyDichVu (
    MaDangKy INT IDENTITY(1,1) PRIMARY KEY,
    MaHopDong INT FOREIGN KEY REFERENCES HopDong(MaHopDong),
    MaDichVu INT FOREIGN KEY REFERENCES DichVu(MaDichVu),
    SoLuong INT DEFAULT 1,
    CONSTRAINT UQ_HopDong_DichVu UNIQUE (MaHopDong, MaDichVu) -- Chặn trùng
);

-- 8. CHỈ SỐ ĐIỆN NƯỚC
CREATE TABLE ChiSoDienNuoc (
    MaGhi INT IDENTITY(1,1) PRIMARY KEY,
    MaHopDong INT FOREIGN KEY REFERENCES HopDong(MaHopDong),
    MaNguoiGhi INT FOREIGN KEY REFERENCES TaiKhoan(MaTaiKhoan),
    Thang INT NOT NULL, Nam INT NOT NULL,
    DienCu INT DEFAULT 0, DienMoi INT DEFAULT 0,
    NuocCu INT DEFAULT 0, NuocMoi INT DEFAULT 0,
    CONSTRAINT UQ_ChiSo_Thang UNIQUE (MaHopDong, Thang, Nam) -- Chặn trùng
);

-- 9. HÓA ĐƠN
CREATE TABLE HoaDon (
    MaHoaDon INT IDENTITY(1,1) PRIMARY KEY,
    MaHopDong INT FOREIGN KEY REFERENCES HopDong(MaHopDong),
    MaNguoiLap INT FOREIGN KEY REFERENCES TaiKhoan(MaTaiKhoan),
    Thang INT NOT NULL, Nam INT NOT NULL,
    TongTien DECIMAL(18, 0) DEFAULT 0,
    TrangThai NVARCHAR(30) DEFAULT 'CHUA_THANH_TOAN',
    NgayThanhToan DATETIME,
    CONSTRAINT UQ_HoaDon_Thang UNIQUE (MaHopDong, Thang, Nam) -- Chặn trùng
);

-- 10. CHI TIẾT HÓA ĐƠN
CREATE TABLE ChiTietHoaDon (
    MaChiTiet INT IDENTITY(1,1) PRIMARY KEY,
    MaHoaDon INT FOREIGN KEY REFERENCES HoaDon(MaHoaDon),
    MaDichVu INT FOREIGN KEY REFERENCES DichVu(MaDichVu), -- Được phép NULL (Tiền phòng)
    TenKhoanThu NVARCHAR(100),
    SoLuong INT, DonGia DECIMAL(18, 0), ThanhTien DECIMAL(18, 0)
);
GO

USE QuanLyNhaTroDB;
GO

PRINT N'--- BẮT ĐẦU TẠO DỮ LIỆU MẪU PHONG PHÚ ---';

-- 1. TẠO TÀI KHOẢN (2 Admin, 5 Khách)
INSERT INTO TaiKhoan (TenDangNhap, MatKhau, HoTenHienThi, VaiTro) VALUES 
('admin_chu', '123', N'Ông Chủ Trọ', 'ADMIN'),          -- ID: 1
('admin_quanly', '123', N'Quản Lý Hùng', 'ADMIN'),       -- ID: 2
('khach_tuan', '123', N'Trần Văn Tuấn', 'KHACH'),        -- ID: 3
('khach_lan', '123', N'Nguyễn Thị Lan', 'KHACH'),        -- ID: 4
('khach_hung', '123', N'Lê Văn Hưng', 'KHACH'),          -- ID: 5
('khach_hoa', '123', N'Phạm Thị Hoa', 'KHACH'),          -- ID: 6
('khach_dat', '123', N'Ngô Thành Đạt', 'KHACH');         -- ID: 7

-- 2. TẠO HỒ SƠ KHÁCH THUÊ
INSERT INTO KhachThue (MaTaiKhoan, HoTen, CCCD, SoDienThoai, QueQuan) VALUES 
(3, N'Trần Văn Tuấn', '001099000001', '0912345678', N'Hà Nội'),
(4, N'Nguyễn Thị Lan', '001099000002', '0987654321', N'Hải Phòng'),
(5, N'Lê Văn Hưng', '001099000003', '0909009009', N'Nam Định'),
(6, N'Phạm Thị Hoa', '001099000004', '0911223344', N'Thanh Hóa'),
(7, N'Ngô Thành Đạt', '001099000005', '0922334455', N'Nghệ An');

-- 3. TẠO LOẠI PHÒNG
INSERT INTO LoaiPhong (TenLoai, GiaNiemYet) VALUES 
(N'Studio Giá Rẻ', 3000000),      -- ID: 1
(N'1 Khách 1 Ngủ', 4500000),      -- ID: 2
(N'Căn Hộ Mini (Ban công)', 5500000); -- ID: 3

-- 4. TẠO PHÒNG (Toà nhà 3 tầng, mỗi tầng 2 phòng)
INSERT INTO Phong (SoPhong, Tang, MaLoaiPhong, TrangThai) VALUES 
('P.101', 1, 1, 'DANG_O'),   -- Tuấn ở
('P.102', 1, 1, 'DANG_O'),   -- Lan ở
('P.201', 2, 2, 'DANG_O'),   -- Hưng ở (Gia đình)
('P.202', 2, 2, 'TRONG'),    -- Đang trống
('P.301', 3, 3, 'DANG_O'),   -- Hoa ở
('P.302', 3, 3, 'BAO_TRI');  -- Đang sửa chữa

-- 5. TẠO DỊCH VỤ
INSERT INTO DichVu (TenDichVu, DonViTinh, DonGia) VALUES 
(N'Điện', 'KWH', 4000),          -- ID: 1 (4k/số)
(N'Nước', 'KHOI', 25000),        -- ID: 2 (Tính theo khối: 25k/khối)
(N'Internet', 'PHONG', 150000),  -- ID: 3
(N'Rác', 'PHONG', 30000),        -- ID: 4
(N'Gửi Xe Máy', 'XE', 100000);   -- ID: 5

-- 6. TẠO HỢP ĐỒNG (4 Hợp đồng đang chạy)

-- HĐ 1: Tuấn ở P.101 (Ở 1 mình)
INSERT INTO HopDong (MaPhong, MaKhach, MaNguoiTao, SoNguoiO, GiaThueChot, TienCoc, NgayBatDau) 
VALUES (1, 1, 1, 1, 3000000, 3000000, '2025-01-01'); -- ID: 1

-- HĐ 2: Lan ở P.102 (Ở 2 người)
INSERT INTO HopDong (MaPhong, MaKhach, MaNguoiTao, SoNguoiO, GiaThueChot, TienCoc, NgayBatDau) 
VALUES (2, 2, 1, 2, 3000000, 3000000, '2025-06-15'); -- ID: 2

-- HĐ 3: Hưng ở P.201 (Gia đình 3 người, thuê phòng to)
INSERT INTO HopDong (MaPhong, MaKhach, MaNguoiTao, SoNguoiO, GiaThueChot, TienCoc, NgayBatDau) 
VALUES (3, 3, 2, 3, 4500000, 4500000, '2025-09-01'); -- ID: 3 (Do Quản lý tạo)

-- HĐ 4: Hoa ở P.301 (Vừa mới vào ở tháng 11)
INSERT INTO HopDong (MaPhong, MaKhach, MaNguoiTao, SoNguoiO, GiaThueChot, TienCoc, NgayBatDau) 
VALUES (5, 4, 1, 1, 5500000, 5500000, '2025-11-01'); -- ID: 4

-- 7. ĐĂNG KÝ DỊCH VỤ

-- HĐ 1 (Tuấn): Điện, Nước, Net, Rác, 1 Xe
INSERT INTO DangKyDichVu (MaHopDong, MaDichVu, SoLuong) VALUES (1,1,1), (1,2,1), (1,3,1), (1,4,1), (1,5,1);

-- HĐ 2 (Lan): Điện, Nước, Net, Rác (Không gửi xe)
INSERT INTO DangKyDichVu (MaHopDong, MaDichVu, SoLuong) VALUES (2,1,1), (2,2,1), (2,3,1), (2,4,1);

-- HĐ 3 (Hưng): Điện, Nước, Net, Rác, 2 Xe
INSERT INTO DangKyDichVu (MaHopDong, MaDichVu, SoLuong) VALUES (3,1,1), (3,2,1), (3,3,1), (3,4,1), (3,5,2);

-- HĐ 4 (Hoa): Điện, Nước, Rác (Không dùng Net của nhà trọ)
INSERT INTO DangKyDichVu (MaHopDong, MaDichVu, SoLuong) VALUES (4,1,1), (4,2,1), (4,4,1);


-- 8. DỮ LIỆU VẬN HÀNH THÁNG 10 (QUÁ KHỨ - ĐÃ THANH TOÁN)
-- Chỉ có Tuấn, Lan, Hưng ở. Hoa chưa vào.

-- Ghi điện nước T10
INSERT INTO ChiSoDienNuoc (MaHopDong, MaNguoiGhi, Thang, Nam, DienCu, DienMoi, NuocCu, NuocMoi) VALUES
(1, 1, 10, 2025, 1000, 1050, 50, 55), -- Tuấn: 50 điện, 5 khối nước
(2, 1, 10, 2025, 2000, 2100, 80, 90), -- Lan: 100 điện, 10 khối nước
(3, 2, 10, 2025, 500, 650, 20, 35);   -- Hưng: 150 điện, 15 khối nước

-- Hóa đơn T10 (Giả lập số liệu tổng)
INSERT INTO HoaDon (MaHopDong, MaNguoiLap, Thang, Nam, TongTien, TrangThai, NgayThanhToan) VALUES
(1, 1, 10, 2025, 3605000, 'DA_THANH_TOAN', '2025-10-05'),
(2, 1, 10, 2025, 3930000, 'DA_THANH_TOAN', '2025-10-06'),
(3, 2, 10, 2025, 5805000, 'DA_THANH_TOAN', '2025-10-07');

-- 9. DỮ LIỆU VẬN HÀNH THÁNG 11 (HIỆN TẠI - CHƯA THANH TOÁN)
-- Tất cả 4 người đều ở.

-- Ghi điện nước T11 (Số cũ lấy từ số mới tháng trước)
INSERT INTO ChiSoDienNuoc (MaHopDong, MaNguoiGhi, Thang, Nam, DienCu, DienMoi, NuocCu, NuocMoi) VALUES
(1, 1, 11, 2025, 1050, 1120, 55, 60), -- Tuấn: 70 điện, 5 nước
(2, 1, 11, 2025, 2100, 2180, 90, 98), -- Lan: 80 điện, 8 nước
(3, 2, 11, 2025, 650, 850, 35, 55),   -- Hưng: 200 điện, 20 nước (Gia đình dùng nhiều)
(4, 1, 11, 2025, 0, 30, 0, 3);        -- Hoa: 30 điện, 3 nước (Mới vào)

-- Hóa đơn T11 (Trạng thái CHƯA THANH TOÁN)
INSERT INTO HoaDon (MaHopDong, MaNguoiLap, Thang, Nam, TongTien, TrangThai) VALUES
(1, 1, 11, 2025, 3685000, 'CHUA_THANH_TOAN'), -- Tuấn
(2, 1, 11, 2025, 3800000, 'CHUA_THANH_TOAN'), -- Lan
(3, 2, 11, 2025, 6230000, 'CHUA_THANH_TOAN'), -- Hưng
(4, 1, 11, 2025, 5725000, 'CHUA_THANH_TOAN'); -- Hoa

-- Chi tiết hóa đơn cho Tuấn (Tháng 11) để test hiển thị
-- Tổng: 3.685.000
INSERT INTO ChiTietHoaDon (MaHoaDon, MaDichVu, TenKhoanThu, SoLuong, DonGia, ThanhTien) VALUES
(4, NULL, N'Tiền phòng T11', 1, 3000000, 3000000),
(4, 1, N'Tiền điện (1050-1120)', 70, 4000, 280000),
(4, 2, N'Tiền nước (55-60)', 5, 25000, 125000),
(4, 3, N'Internet', 1, 150000, 150000),
(4, 4, N'Vệ sinh rác', 1, 30000, 30000),
(4, 5, N'Gửi xe máy', 1, 100000, 100000);

PRINT N'--- TẠO DỮ LIỆU HOÀN TẤT ---';
GO

SELECT 
    P.SoPhong, 
    K.HoTen, 
    HD.TongTien, 
    HD.TrangThai 
FROM HoaDon HD
JOIN HopDong H ON HD.MaHopDong = H.MaHopDong
JOIN Phong P ON H.MaPhong = P.MaPhong
JOIN KhachThue K ON H.MaKhach = K.MaKhach
WHERE HD.Thang = 11;

SELECT MaHopDong, MaPhong, TrangThai, NgayKetThuc FROM HopDong WHERE MaPhong = [ID_CỦA_PHÒNG_LỖI];
-- Ví dụ: SELECT MaHopDong, MaPhong, TrangThai, NgayKetThuc FROM HopDong WHERE MaPhong = 4;