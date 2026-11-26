from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+mysqldb://q8RRj2hfPhtFxgi.root:AIFwbXdlFBx0sVL5@gateway01.ap-northeast-1.prod.aws.tidbcloud.com:4000/test"
# DATABASE_URL = "mysql+mysqldb://q8RRj2hfPhtFxgi.root:AIFwbXdlFBx0sVL5@gateway01"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl":{
            "ca": "/etc/ssl/certs/ca-certificates.crt"
        }
    }
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()