from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


SQLALCHEMY_DATABASE_URL= "sqlite:///./blog.db"

engine=create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread":False},
)

SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)


class Base(DeclarativeBase):
    pass

def get_db():
    with SessionLocal() as db:
        yield db ###  During the route (yield db): yield pauses get_db() and hands that db object to your route function (e.g., to query posts or save a user).