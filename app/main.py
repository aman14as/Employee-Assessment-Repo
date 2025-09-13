from fastapi import FastAPI, Depends
from .db import init_db, get_db
from .services import EmployeeService
from .auth import get_auth
from .schemas import EmployeeCreate, EmployeeUpdate, EmployeeOut
from typing import List, Optional
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import HTTPException, status

app = FastAPI(title='Employee Assessment API')


@app.on_event('startup')
async def startup_event():
    await init_db()

_service = EmployeeService(get_db())
_auth = get_auth()


@app.post('/token')
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    user = _auth.authenticate(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail='Incorrect username or password')
    access_token = _auth.create_access_token(data={'sub': user.username})
    return {'access_token': access_token, 'token_type': 'bearer'}


@app.post('/employees', response_model=EmployeeOut, status_code=status.HTTP_201_CREATED)
async def create_employee(emp: EmployeeCreate, current_user=Depends(_auth.get_current_user)):
    return await _service.create_employee(emp)

@app.get('/employees/{employee_id}', response_model=EmployeeOut)
async def get_employee(employee_id: str):
    return await _service.get_employee(employee_id)

@app.put('/employees/{employee_id}', response_model=EmployeeOut)
async def update_employee(employee_id: str, upd: EmployeeUpdate, current_user=Depends(_auth.get_current_user)):
    return await _service.update_employee(employee_id, upd)

@app.delete('/employees/{employee_id}')
async def delete_employee(employee_id: str, current_user=Depends(_auth.get_current_user)):
    return await _service.delete_employee(employee_id)

@app.get('/employees', response_model=List[EmployeeOut])
async def list_employees(department: Optional[str] = None, skip: int = 0, limit: int = 100):
    return await _service.list_employees(department, skip, limit)

@app.get('/employees/avg-salary')
async def avg_salary():
    return await _service.avg_salary_by_department()

@app.get('/employees/search', response_model=List[EmployeeOut])
async def search_employees(skill: str, skip: int = 0, limit: int = 100):
    return await _service.search_by_skill(skill, skip, limit)
