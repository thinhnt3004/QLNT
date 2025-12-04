# File: backend/check_driver.py
import pyodbc

print("--- DANH SÁCH DRIVER ĐÃ CÀI TRÊN MÁY ---")
drivers = pyodbc.drivers()
for driver in drivers:
    print(f"👉 {driver}")