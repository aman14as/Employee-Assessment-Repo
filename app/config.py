import os

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
DB_NAME = os.getenv('DB_NAME', 'assessment_db')
COLL_NAME = os.getenv('COLL_NAME', 'employees')
JWT_SECRET = os.getenv('JWT_SECRET', 'CHANGE_THIS_SECRET_FOR_PRODUCTION')
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24
