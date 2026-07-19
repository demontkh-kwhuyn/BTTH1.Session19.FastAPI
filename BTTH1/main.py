from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from app.database import engine, Base, get_db
from app.schemas import WarehouseCreate, WarehouseDetailResponse, PackageUpdate, PackageResponse
from app import service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Supply Chain Management API")

@app.post("/warehouses", response_model=WarehouseDetailResponse, status_code=status.HTTP_201_CREATED)
def create_warehouse_api(warehouse: WarehouseCreate, db: Session = Depends(get_db)):
    return service.create_warehouse(db=db, warehouse_data=warehouse)

@app.get("/warehouses/{warehouse_id}", response_model=WarehouseDetailResponse)
def get_warehouse_api(warehouse_id: int, db: Session = Depends(get_db)):
    return service.get_warehouse_detail(db=db, warehouse_id=warehouse_id)

@app.patch("/packages/{package_id}", response_model=PackageResponse)
def update_package_api(package_id: int, package: PackageUpdate, db: Session = Depends(get_db)):
    return service.update_package(db=db, package_id=package_id, package_data=package)

@app.delete("/waybills/{waybill_id}")
def delete_waybill_api(waybill_id: int, db: Session = Depends(get_db)):
    return service.delete_waybill(db=db, waybill_id=waybill_id)