from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATBASE_URL = "mysql+mysqlconnector://root:rohma,9919519413@Localhost/doctor_appointment"

engine = create_engine(SQLALCHEMY_DATBASE_URL,connect_args={"auth_plugin":"mysql_native_password"})

sessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()

