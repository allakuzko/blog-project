# Blog Project

Full stack застосунок — Django REST API + React frontend.

## Структура
- `backend/` — Django + DRF API
- `frontend/` — React застосунок

## Запуск backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
```

## Запуск frontend
```bash
cd frontend
npm install
npm start
```
