from sqlmodel import SQLModel, create_engine, Session # pyright: ignore[reportMissingImports]


database_url = "sqlite:///./orders.db"



engine = create_engine(database_url, echo=True)

def create_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session