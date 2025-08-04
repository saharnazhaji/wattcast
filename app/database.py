from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv('DATABASE_URL')

# Database engine
engine = create_engine(DATABASE_URL)
# Session
sessionlocal = sessionmaker(autocmmit=False, autoflush=False, bind=engine)
# Base class
base = declarative_base()
