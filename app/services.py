from typing import List, Optional, Dict, Any
from pymongo.errors import DuplicateKeyError
from .db import get_db
from .schemas import EmployeeCreate, EmployeeUpdate
from .models import date_to_datetime, doc_to_employee
from fastapi import HTTPException
from datetime import date

class EmployeeService:
    def __init__(self, db):
        self._coll = db.employees

    async def create_employee(self, emp: EmployeeCreate) -> Dict[str, Any]:
        doc = emp.dict()
        doc['joining_date'] = date_to_datetime(doc['joining_date'])
        try:
            res = await self._coll.insert_one(doc)
        except DuplicateKeyError:
            raise HTTPException(status_code=400, detail='employee_id must be unique')
        created = await self._coll.find_one({'_id': res.inserted_id})
        return doc_to_employee(created)

    async def get_employee(self, employee_id: str) -> Dict[str, Any]:
        doc = await self._coll.find_one({'employee_id': employee_id})
        if not doc:
            raise HTTPException(status_code=404, detail='Employee not found')
        return doc_to_employee(doc)

    async def update_employee(self, employee_id: str, upd: EmployeeUpdate) -> Dict[str, Any]:
        data = upd.dict(exclude_unset=True)
        if 'joining_date' in data and isinstance(data['joining_date'], date):
            data['joining_date'] = date_to_datetime(data['joining_date'])
        if not data:
            return await self.get_employee(employee_id)
        res = await self._coll.update_one({'employee_id': employee_id}, {'$set': data})
        if res.matched_count == 0:
            raise HTTPException(status_code=404, detail='Employee not found')
        doc = await self._coll.find_one({'employee_id': employee_id})
        return doc_to_employee(doc)

    async def delete_employee(self, employee_id: str) -> Dict[str, Any]:
        res = await self._coll.delete_one({'employee_id': employee_id})
        if res.deleted_count == 0:
            raise HTTPException(status_code=404, detail='Employee not found')
        return {'detail': 'Employee deleted successfully'}

    async def list_employees(self, department: Optional[str] = None, skip: int = 0, limit: int = 100) -> List[Dict[str, Any]]:
        q = {}
        if department:
            q['department'] = department
        cursor = self._coll.find(q).sort('joining_date', -1).skip(skip).limit(limit)
        out = []
        async for doc in cursor:
            out.append(doc_to_employee(doc))
        return out

    async def avg_salary_by_department(self) -> List[Dict[str, Any]]:
        pipeline = [
            {'$group': {'_id': '$department', 'avg_salary': {'$avg': '$salary'}}},
            {'$project': {'_id': 0, 'department': '$_id', 'avg_salary': {'$round': ['$avg_salary', 0]}}}
        ]
        cursor = self._coll.aggregate(pipeline)
        out = []
        async for doc in cursor:
            out.append(doc)
        return out

    async def search_by_skill(self, skill: str, skip: int = 0, limit: int = 100) -> List[Dict[str, Any]]:
        q = {'skills': skill}
        cursor = self._coll.find(q).skip(skip).limit(limit)
        out = []
        async for doc in cursor:
            out.append(doc_to_employee(doc))
        return out
