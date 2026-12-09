from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_database_ffgp_user:Lqgjdtaa92iZBi9O5vpLtMbuRMaJqXvS@dpg-dcce1ueq1p3s73fs6ujg-a.oregon-postgres.render.com/student_database_ffgp"
engine=create_engine(DATABASE_URL)
SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base=declarative_base()