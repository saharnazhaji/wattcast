from .database import engine
from .models  import weatherdata
from .database import base

print('Creating database tables...')
base.metadata.create_all(bind=engine)
print('Done.')