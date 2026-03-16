# AURA CRM

AURA Group uchun Django + PostgreSQL asosidagi professional CRM tizim.

## Texnologiya
- Backend: Django
- DB: PostgreSQL (fallback: SQLite)
- Frontend: Django Templates + CSS
- Auth: Django Auth
- Roles: Django Groups

## Modullar
- Dashboard (KPI va chartlar)
- Clients
- Leads (sales pipeline)
- Projects
- Tasks (individual, group, general)
- Employees
- Finance
- Startup Ideas
- Reports
- User Management

## Ishga tushirish
1. Virtual env:
   - `python -m venv .venv`
2. Install:
   - `.venv\\Scripts\\pip install -r requirements.txt`
3. Env:
   - `.env.example` dan `.env` yarating va qiymatlarni to'ldiring.
4. Migratsiya:
   - `.venv\\Scripts\\python manage.py migrate`
5. Rollarni yaratish:
   - `.venv\\Scripts\\python manage.py bootstrap_roles`
6. Superuser:
   - `.venv\\Scripts\\python manage.py createsuperuser`
7. Run:
   - `.venv\\Scripts\\python manage.py runserver`

## Telegram integratsiya
- `.env` ichida `TELEGRAM_BOT_TOKEN` ni bering.
- Task biriktirilganda xodimga xabar yuboriladi.
- Task `Tugallangan` bo'lsa admin(lar)ga xabar yuboriladi.

## Rollar
- Admin
- Sales Manager
- Marketing Manager
- Developer
- Finance Manager

## Eslatma
- PostgreSQL ishlatish uchun `.env`da `POSTGRES_DB` ni to'ldiring.
- Agar `POSTGRES_DB` bo'sh bo'lsa, tizim SQLite bilan ishga tushadi.
