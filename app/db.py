from motor.motor_asyncio import AsyncIOMotorClient
from .config import MONGO_URI, DB_NAME, COLL_NAME

class Database:
    def __init__(self, uri: str = MONGO_URI, db_name: str = DB_NAME):
        self.client = AsyncIOMotorClient(uri)
        self.db = self.client[db_name]
        self.employees = self.db[COLL_NAME]

    async def init_db(self):
        
        await self.employees.create_index('employee_id', unique=True)
        await self.employees.create_index([('department', 1), ('joining_date', -1)])
        
        validator = {
            '$jsonSchema': {
                'bsonType': 'object',
                'required': ['employee_id', 'name', 'department', 'salary', 'joining_date', 'skills'],
                'properties': {
                    'employee_id': {'bsonType': 'string'},
                    'name': {'bsonType': 'string'},
                    'department': {'bsonType': 'string'},
                    'salary': {'bsonType': 'int'},
                    'joining_date': {'bsonType': 'date'},
                    'skills': {'bsonType': 'array', 'items': {'bsonType': 'string'}}
                }
            }
        }
        try:
            await self.db.create_collection(COLL_NAME, validator=validator)
        except Exception:
            try:
                await self.db.command({'collMod': COLL_NAME, 'validator': validator, 'validationLevel': 'moderate'})
            except Exception:
                pass


_db = Database()

async def init_db():
    await _db.init_db()

def get_db():
    return _db
