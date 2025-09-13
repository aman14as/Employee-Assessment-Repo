
from datetime import datetime, date, time
from typing import Dict, Any

def date_to_datetime(d: date) -> datetime:
    return datetime.combine(d, time.min)

def doc_to_employee(doc: Dict[str, Any]) -> Dict[str, Any]:
    if not doc:
        return None
    jdate = doc.get('joining_date')
    if isinstance(jdate, datetime):
        jdate = jdate.date().isoformat()
    return {
        'id': str(doc.get('_id')),
        'employee_id': doc.get('employee_id'),
        'name': doc.get('name'),
        'department': doc.get('department'),
        'salary': doc.get('salary'),
        'joining_date': jdate,
        'skills': doc.get('skills', []),
    }
