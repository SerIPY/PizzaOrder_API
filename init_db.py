from src.database import engine,Base
from src.models import User,Order


Base.metadata.create_all(bind=engine)
