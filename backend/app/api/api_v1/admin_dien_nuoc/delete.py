from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.chi_so_dien_nuoc import ChiSoDienNuoc

router = APIRouter()

@router.delete("/history/{ma_ghi}")
def delete_utility_record(ma_ghi: int, db: Session = Depends(get_db)):
    """
    API xóa một bản ghi chỉ số điện nước theo MaGhi.
    """
    record = db.query(ChiSoDienNuoc).filter(ChiSoDienNuoc.MaGhi == ma_ghi).first()

    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy bản ghi chỉ số với MaGhi={ma_ghi}"
        )

    # Nếu bản ghi này đã được dùng để lập hóa đơn, SQLAlchemy sẽ tự động báo lỗi
    # về ràng buộc khóa ngoại (Foreign Key Constraint) nếu bạn chưa xử lý.
    
    db.delete(record)
    db.commit()
    
    return {"message": f"Đã xóa thành công bản ghi chỉ số MaGhi={ma_ghi}"}