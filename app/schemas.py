from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import date

class EmployeeBase(BaseModel):
    employee_id: str = Field(..., example='E123')
    name: str
    department: str
    salary: int
    joining_date: date
    skills: List[str] = Field(default_factory=list)

    @validator('salary')
    def salary_positive(cls, v):
        if v < 0:
            raise ValueError('salary must be >= 0')
        return v

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    name: Optional[str]
    department: Optional[str]
    salary: Optional[int]
    joining_date: Optional[date]
    skills: Optional[List[str]]

    @validator('salary')
    def salary_positive(cls, v):
        if v is not None and v < 0:
            raise ValueError('salary must be >= 0')
        return v

class EmployeeOut(EmployeeBase):
    id: str
