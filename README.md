# Mobyar — Database Course Project (Phase 2 + Phase 3)

An integrated system for **mobile phone store management** and **mobile phone repair center management**, designed for a single store and a single repair center.

## Technologies

- **DBMS:** PostgreSQL
- **Backend:** FastAPI (Python) + SQLAlchemy (raw SQL queries)
- **Frontend:** React + Vite
- **Deployment:** Docker Compose

---

## Quick Start (Recommended)

### 1. Prerequisites

- Docker and Docker Compose must be installed.

### 2. Set the JWT secret

Copy the example environment file and set `JWT_SECRET_KEY` to a random string of at least 32 characters. The backend refuses to start without it.

```bash
cp .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(48))"   # paste the output into JWT_SECRET_KEY
```

### 3. Run the Application

From the project root directory, execute:

```bash
docker compose up --build
```

### 4. Access the Application

- **Frontend:** http://localhost:5173
- **Backend (Swagger UI):** http://localhost:8000/api/v1/docs
- **Health Check:** http://localhost:8000/health

### 5. Sample Users (Seed Data)

| Role | Phone | Password |
|---|---|---|
| Admin | 09120000000 | admin123 |
| Staff | 09121111111 | staff123 |
| Customer | 09123333333 | cust123 |

---

## Project Structure

```text
mobyar/
  sql/
    01_schema.sql
    02_triggers.sql
    03_views.sql
    04_seed.sql
  backend/
    app/
      core/
      routers/
      schemas/
      main.py
    requirements.txt
    Dockerfile
  frontend/
    src/
      pages/
      components/
      api.js
      App.jsx
      main.jsx
      styles.css
    package.json
    vite.config.js
    Dockerfile
  docker-compose.yml
  PHASE2_LOGICAL_DESIGN.md
  REPORT_DATABASE.md
  REPORT_FINAL.md
  .env.example
  README.md
```

---

## Key Database Features (Based on Project Requirements)

- **Inventory management and prevention of negative stock:** Inventory deductions and the prevention of negative stock are enforced at the database level using triggers.
- **RepairOrder price snapshot:** The `price_at_time` column in `RepairOrder` is populated with the value of `service.current_price` when the repair order is created. This value remains unchanged even if the service price is updated later.
- **SaleItem price snapshot:** The `price_at_time` column in `SaleItem` is populated with the value of `product.current_price` when the sale item is created. This value remains unchanged even if the product price is updated later.
- **Sale total price consistency:** `sale.total_price` is derived from its sale items but stored for performance reasons. Database triggers keep it synchronized with the underlying sale items.

---

## Resetting the Database

If the application has already been run and you want to reinitialize the database and apply the seed data from scratch, execute:

```bash
docker compose down -v
docker compose up --build
```

**Note:** The `-v` option removes Docker volumes, including the database volume. This permanently deletes the database data stored in that volume.
