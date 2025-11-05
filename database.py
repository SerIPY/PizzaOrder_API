from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker


engine=create_engine('postgresql://127.0.0.1@5500/serstri5',
    echo=True
)

Base=declarative_base()

Session=sessionmaker()