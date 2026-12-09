# ShopTrack

**Python inventory and sales tracker for Koozie Corner, a small shop in Taif, Saudi Arabia**

Course project for **SEN0414 Advanced Programming**, Istanbul Kültür University, 2026–2027 Fall.

---

## The problem

The shop tracks its stock and sales in Excel sheets and a paper notebook that often do not match. Popular products run out without warning, reordering is guesswork, and the owner spends about 4–5 hours a week counting stock and checking sales.

## The solution

ShopTrack is a simple web app that the owner and staff can use from a phone or laptop.

**Live site:** https://malakaasu.pythonanywhere.com · **User guide:** [`docs/user_guide.md`](docs/user_guide.md)

| Page | What it does | Who can use it |
|---|---|---|
| `/auth/setup`, `/auth/login` | Create the owner account on first run; sign in and out | Everyone |
| `/products/` | Product list with live stock; low-stock rows highlighted; stock-in from suppliers | Owner, staff |
| `/products/new`, `/products/<id>/edit` | Add and edit products (name, price, reorder level) | Owner |
| `/sales/` | Record a sale (stock goes down automatically); sales history; export sales as CSV | Owner, staff |
| `/dashboard/` | Sales in the last 7 days, daily sales chart, top 5 products, low-stock alerts, add staff accounts | Owner |
| `/data/import` | Import the product list from a CSV file, validated with SHACL; rejected rows listed with line number and reason | Owner |
| `/data/products.jsonld` | Export all products as JSON-LD with schema.org terms | Owner |

## Customer

Koozie Corner, Taif, Saudi Arabia. Contact: Hiyam Yassin, owner of the shop.

## Users

| User | What they do |
|---|---|
| Shop owner | Manages products and staff, checks the dashboard and alerts, decides what to reorder |
| Shop staff | Record sales and register stock arriving from suppliers |

## Architecture

```
┌──────────────────────────────────────────────────────────┐
│  Presentation: Flask blueprints + Jinja templates        │
│  auth · products · sales · dashboard · data (import)     │
│  access control: login_required / owner_required        │
└────────────────────────────┬─────────────────────────────┘
                             ▼
┌──────────────────────────────────────────────────────────┐
│  Services: SaleService, ReportService, ImportService     │
└────────────────────────────┬─────────────────────────────┘
                             ▼
┌──────────────────────────────────────────────────────────┐
│  Models (SQLAlchemy + SQLite): Product, StockMovement,   │
│  Sale, SaleItem, User                                    │
└──────────────────────────────────────────────────────────┘
   CSV validation: RDFLib + pySHACL · Charts: matplotlib
```

## Diagrams

All diagrams, with explanations, are in [`docs/diagrams.md`](docs/diagrams.md): use case, architecture, two workflows (recording a sale, importing products), a sequence diagram and a class diagram.

### Use case
![Use case diagram](docs/diagram_usecase.png)

### Architecture
![Architecture](docs/diagram_architecture.png)

### Workflow: recording a sale
![Workflow: recording a sale](docs/diagram_workflow_sale.png)

## Repository structure

```
shoptrack--0414/
├── app/
│   ├── __init__.py      application factory, registers the blueprints
│   ├── auth.py          sign-in, owner/staff decorators, staff accounts
│   ├── models/          Product, StockMovement, Sale, SaleItem, User
│   ├── services/        sale, report (dashboard) and import/export logic
│   ├── routes/          products, sales, dashboard, data (import/export)
│   └── templates/       HTML pages
├── docs/                test report, user guide and diagrams
├── tests/               pytest tests (38)
├── proposal/            proposal files saved from the Proposal Workbench
├── requirements.txt
└── run.py
```

## Tech stack

| Purpose | Library |
|---|---|
| Web app | Flask |
| Database | Flask-SQLAlchemy + SQLite |
| Charts | matplotlib |
| CSV validation and JSON-LD export | RDFLib, pySHACL (SHACL shape, schema.org terms) |
| Security | werkzeug.security (password hashing) |
| Testing | pytest |

## Course topics applied

- **Object-oriented programming:** model classes with behaviour (`Product.add_stock`, `remove_stock`, `needs_reorder`), service classes
- **Modules and packages:** `app.models`, `app.services`, `app.routes`
- **Exception handling:** custom exceptions `NotEnoughStockError`, `EmptySaleError`, `ImportFileError`; a failed sale is rolled back
- **Decorators:** `login_required` and `owner_required` in `app/auth.py`
- **Generators:** `iter_rows` reads an imported CSV one row at a time
- **File I/O:** CSV import, CSV export of sales, JSON-LD export of products
- **Unit testing:** 38 pytest tests (see `docs/test_report.md`)

## Getting started

```bash
git clone https://github.com/Malak600/shoptrack--0414.git
cd shoptrack--0414
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
pytest                          # 38 tests should pass
python run.py                   # then open http://127.0.0.1:5000/auth/login
```

On the first visit you create the **owner** account. The owner can then add staff accounts from the dashboard.

You need Python 3.11 or newer.

### CSV import format

```
name,price,stock,reorder_level
Arabic Coffee 250g,25,40,10
Tea 500g,18.5,30,5
```

`reorder_level` is optional (default 5). Common column names also work, such as `Product`, `Price (SAR)`, `Quantity`. In Excel, save the sheet with *Save as > CSV UTF-8*.

A step-by-step guide for the shop is in [`docs/user_guide.md`](docs/user_guide.md).

## Team

| Member | Role | Owns |
|---|---|---|
| Malak Alfakavi | Team lead | Products and stock-in, dashboard and alerts, sign-in and permissions |
| Raghd Alfakavi | Release and quality lead | Sales recording and CSV export, CSV import with validation |

## Milestones

| Date | Milestone | Status |
|---|---|---|
| 2026-10-24 | Proposal handed in, repository created, shop owner interviewed by WhatsApp | ✅ Done |
| 2026-11-14 | Product and stock module with database and tests | ✅ Done (17 Nov) |
| 2026-11-28 | Sales recording and CSV import with validation | ✅ Done (20 Nov) |
| 2026-12-12 | Dashboard with charts and alerts; test report | ✅ Done (dashboard 17 Nov, test report 27 Nov) |
| 2026-12-10 | Release v1.0, online trial with the shop owner, final submission | ✅ Done (Submitted in 09 Nov 2026 )|

## How we work

- Each member commits from their **own GitHub account**.
- Every work-log entry in the Proposal Workbench links the commit that shows the work.
- Code follows PEP 8, and all tests must pass before a commit is pushed.

## License

MIT
