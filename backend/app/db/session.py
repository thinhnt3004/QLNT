
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import urllib.parse
server = 'LAPTOP-RQL701VS' 
database = 'QLNT' 
driver = 'ODBC Driver 17 for SQL Server'
connection_string = f'DRIVER={{{driver}}};SERVER={server};DATABASE={database};Trusted_Connection=yes';'CharacterSet=UTF-8;'
params = urllib.parse.quote_plus(connection_string)
SQLALCHEMY_DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True,fast_executemany=True, use_setinputsizes=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()