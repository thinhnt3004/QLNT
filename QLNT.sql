create database QLNT
use QLNT
CREATE TABLE TaiKhoan (
    MaTaiKhoan INT IDENTITY(1,1) PRIMARY KEY,
    TenDangNhap NVARCHAR(50) NOT NULL UNIQUE,
    MatKhau NVARCHAR(100) NOT NULL,
    VaiTro NVARCHAR(20) DEFAULT 'KHACH', 
    TrangThai BIT DEFAULT 1
);
GO


CREATE TABLE KhachThue (
    MaKhach INT IDENTITY(1,1) PRIMARY KEY,
    MaTaiKhoan INT UNIQUE, 
    HoTen NVARCHAR(100) NOT NULL, 
    CCCD NVARCHAR(20) NOT NULL UNIQUE,
    SoDienThoai NVARCHAR(15) NOT NULL,
    Email NVARCHAR(100),               
    QueQuan NVARCHAR(200),
    GioiTinh NVARCHAR(10), 
    NgaySinh DATE, 
    NgayCapCCCD DATE,
    AnhChanDung NVARCHAR(MAX), 
    AnhMatTruocCCCD NVARCHAR(MAX),
    AnhMatSauCCCD NVARCHAR(MAX),
    GhiChu NTEXT,
    FOREIGN KEY (MaTaiKhoan) REFERENCES TaiKhoan(MaTaiKhoan)
);
GO

CREATE TABLE LoaiPhong (
    MaLoaiPhong INT IDENTITY(1,1) PRIMARY KEY,
    TenLoai NVARCHAR(50) NOT NULL, 
    GiaNiemYet DECIMAL(18, 0) NOT NULL
);
GO
CREATE TABLE Phong (
    MaPhong INT IDENTITY(1,1) PRIMARY KEY,
    SoPhong NVARCHAR(20) NOT NULL UNIQUE, 
    Tang INT NOT NULL,
    TrangThai NVARCHAR(20) DEFAULT 'TRONG', 
    MaLoaiPhong INT FOREIGN KEY REFERENCES LoaiPhong(MaLoaiPhong)
);
GO
CREATE TABLE DichVu (
    MaDichVu INT IDENTITY(1,1) PRIMARY KEY,
    TenDichVu NVARCHAR(50) NOT NULL, 
    DonViTinh NVARCHAR(20) NOT NULL, 
    DonGia DECIMAL(18, 0) NOT NULL
);
GO

CREATE TABLE HopDong (
    MaHopDong INT IDENTITY(1,1) PRIMARY KEY,
    MaPhong INT NOT NULL FOREIGN KEY REFERENCES Phong(MaPhong),
    MaKhach INT NOT NULL FOREIGN KEY REFERENCES KhachThue(MaKhach),
    SoNguoiO INT DEFAULT 1,
    GiaThueChot DECIMAL(18, 0) NOT NULL,
    TienCoc DECIMAL(18, 0) DEFAULT 0,
    NgayBatDau DATE NOT NULL, 
    NgayKetThuc DATE,        
    TrangThai NVARCHAR(20) DEFAULT 'DANG_HOAT_DONG'
);
GO
CREATE TABLE DangKyDichVu (
    MaDangKy INT IDENTITY(1,1) PRIMARY KEY,
    MaHopDong INT NOT NULL FOREIGN KEY REFERENCES HopDong(MaHopDong),
    MaDichVu INT NOT NULL FOREIGN KEY REFERENCES DichVu(MaDichVu),
    SoLuong INT DEFAULT 1,
    CONSTRAINT UQ_HopDong_DichVu UNIQUE (MaHopDong, MaDichVu)
);
GO
CREATE TABLE ChiSoDienNuoc (
    MaGhi INT IDENTITY(1,1) PRIMARY KEY,
    MaHopDong INT FOREIGN KEY REFERENCES HopDong(MaHopDong),
    Thang INT, Nam INT,
    DienCu INT, DienMoi INT,
    NuocCu INT, NuocMoi INT
);
CREATE TABLE HoaDon (
    MaHoaDon INT IDENTITY(1,1) PRIMARY KEY,
    MaHopDong INT FOREIGN KEY REFERENCES HopDong(MaHopDong),
    Thang INT, Nam INT,
    TongTien DECIMAL(18, 0),
    TrangThai NVARCHAR(30) DEFAULT 'CHUA_THANH_TOAN'
);
CREATE TABLE ChiTietHoaDon (
    MaChiTiet INT IDENTITY(1,1) PRIMARY KEY,
    MaHoaDon INT FOREIGN KEY REFERENCES HoaDon(MaHoaDon),
    MaDichVu INT FOREIGN KEY REFERENCES DichVu(MaDichVu), 
    TenKhoanThu NVARCHAR(100),
    SoLuong INT, DonGia DECIMAL(18, 0), ThanhTien DECIMAL(18, 0)
);
GO
INSERT INTO TaiKhoan (TenDangNhap, MatKhau, VaiTro, TrangThai) VALUES 
('admin', '123456', 'ADMIN', 1),              -- ID: 1
('nguyenvana', '123456', 'KHACH', 1),         -- ID: 2
('lethib', '123456', 'KHACH', 1),             -- ID: 3
('phamvanc', '123456', 'KHACH', 1),           -- ID: 4
('tranthingoc', '123456', 'KHACH', 1),        -- ID: 5
('hoangvane', '123456', 'KHACH', 1);          -- ID: 6
GO



INSERT INTO KhachThue (MaTaiKhoan, HoTen, CCCD, SoDienThoai, Email, QueQuan, GioiTinh, NgaySinh, NgayCapCCCD, GhiChu) VALUES 
(2, N'Nguyễn Văn An', '001090000001', '0901234567', 'an.nv@email.com', N'Hà Nội', N'Nam', '1995-01-15', '2020-05-10', N'Khách làm văn phòng'),
(3, N'Lê Thị Bình', '001090000002', '0902345678', 'binh.lt@email.com', N'Nam Định', N'Nu', '1998-03-20', '2021-06-15', N'Sinh viên năm cuối'),
(4, N'Phạm Văn Cường', '001090000003', '0903456789', 'cuong.pv@email.com', N'Thái Bình', N'Nam', '1992-08-05', '2019-11-20', N'Làm nghề tự do'),
(5, N'Trần Thị Ngọc', '001090000004', '0904567890', 'ngoc.tt@email.com', N'Hải Phòng', N'Nu', '2000-12-12', '2022-01-10', N'Ngoan, đóng tiền đúng hạn'),
(6, N'Hoàng Văn Em', '001090000005', '0905678901', 'em.hv@email.com', N'Nghệ An', N'Nam', '1996-06-30', '2020-02-25', N'Thường xuyên đi công tác');
GO

INSERT INTO LoaiPhong (TenLoai, GiaNiemYet) VALUES 
(N'Phòng Đơn (Tiêu chuẩn)', 2500000), -- ID: 1
(N'Phòng Đôi (Có ban công)', 3500000), -- ID: 2
(N'Phòng VIP (Full nội thất)', 5000000), -- ID: 3
(N'Gác Xép (Giá rẻ)', 1800000),         -- ID: 4
(N'Studio (Bếp riêng)', 4000000);       -- ID: 5
GO


INSERT INTO Phong (SoPhong, Tang, TrangThai, MaLoaiPhong) VALUES 
('P.101', 1, 'DANG_O', 1), -- Phòng đơn
('P.102', 1, 'DANG_O', 2), -- Phòng đôi
('P.201', 2, 'DANG_O', 5), -- Studio
('P.202', 2, 'DANG_O', 3), -- VIP
('P.301', 3, 'DANG_O', 4); -- Gác xép
GO

INSERT INTO DichVu (TenDichVu, DonViTinh, DonGia) VALUES 
(N'Điện', 'KWH', 4000),          -- ID: 1
(N'Nước', 'KHOI', 25000),        -- ID: 2
(N'Internet', 'PHONG', 150000),  -- ID: 3
(N'Vệ sinh rác', 'PHONG', 30000),-- ID: 4
(N'Gửi xe máy', 'XE', 100000);   -- ID: 5
GO

INSERT INTO HopDong (MaPhong, MaKhach, SoNguoiO, GiaThueChot, TienCoc, NgayBatDau, NgayKetThuc, TrangThai) VALUES 
(1, 1, 1, 2500000, 2500000, '2025-01-01', '2026-01-01', 'DANG_HOAT_DONG'), -- Khách 1 ở P.101
(2, 2, 2, 3500000, 3500000, '2025-02-01', '2026-02-01', 'DANG_HOAT_DONG'), -- Khách 2 ở P.102
(3, 3, 1, 4000000, 4000000, '2025-03-15', '2025-09-15', 'DANG_HOAT_DONG'), -- Khách 3 ở P.201
(4, 4, 2, 5000000, 5000000, '2025-01-10', NULL, 'DANG_HOAT_DONG'),         -- Khách 4 ở P.202 (Dài hạn)
(5, 5, 1, 1800000, 1000000, '2025-04-01', '2025-10-01', 'DANG_HOAT_DONG'); -- Khách 5 ở P.301
GO

INSERT INTO DangKyDichVu (MaHopDong, MaDichVu, SoLuong) VALUES 
-- Hợp đồng 1 (P.101): Điện, Nước, Mạng, Rác
(1, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1),
-- Hợp đồng 2 (P.102): Điện, Nước, Mạng, Rác, 2 Xe
(2, 1, 1), (2, 2, 1), (2, 3, 1), (2, 4, 1), (2, 5, 2),
-- Hợp đồng 3 (P.201): Điện, Nước, Mạng
(3, 1, 1), (3, 2, 1), (3, 3, 1),
-- Hợp đồng 4 (P.202): Full dịch vụ
(4, 1, 1), (4, 2, 1), (4, 3, 1), (4, 4, 1), (4, 5, 1),
-- Hợp đồng 5 (P.301): Chỉ Điện, Nước, Rác
(5, 1, 1), (5, 2, 1), (5, 4, 1);
GO


INSERT INTO ChiSoDienNuoc (MaHopDong, Thang, Nam, DienCu, DienMoi, NuocCu, NuocMoi) VALUES 
(1, 10, 2025, 100, 150, 10, 15),  -- HĐ 1 dùng 50 điện, 5 nước
(2, 10, 2025, 200, 280, 20, 30),  -- HĐ 2 dùng 80 điện, 10 nước
(3, 10, 2025, 50, 90, 5, 8),      -- HĐ 3 dùng 40 điện, 3 nước
(4, 10, 2025, 300, 450, 50, 65),  -- HĐ 4 dùng 150 điện, 15 nước
(5, 10, 2025, 10, 35, 1, 3);      -- HĐ 5 dùng 25 điện, 2 nước
GO

INSERT INTO HoaDon (MaHopDong, Thang, Nam, TongTien, TrangThai) VALUES 
(1, 10, 2025, 3005000, 'DA_THANH_TOAN'), -- Phòng 2.5tr + DV ~500k
(2, 10, 2025, 4250000, 'CHUA_THANH_TOAN'),
(3, 10, 2025, 4235000, 'CHUA_THANH_TOAN'),
(4, 10, 2025, 6105000, 'DA_THANH_TOAN'),
(5, 10, 2025, 1980000, 'CHUA_THANH_TOAN');
GO

INSERT INTO ChiTietHoaDon (MaHoaDon, MaDichVu, TenKhoanThu, SoLuong, DonGia, ThanhTien) VALUES 
(1, NULL, N'Tiền thuê phòng T10', 1, 2500000, 2500000), -- Tiền phòng
(1, 1, N'Tiền điện (100-150)', 50, 4000, 200000),        -- Điện 50 số
(1, 2, N'Tiền nước (10-15)', 5, 25000, 125000),          -- Nước 5 khối
(1, 3, N'Internet cáp quang', 1, 150000, 150000),        -- Mạng
(1, 4, N'Vệ sinh rác', 1, 30000, 30000);                 -- Rác
GO