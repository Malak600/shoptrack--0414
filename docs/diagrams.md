# ShopTrack — Diagrams

Diagrams of ShopTrack as it is built (release v1.2). Each diagram is written in Mermaid, so GitHub draws it on this page; a PNG copy of each is in this folder for reports and slides.

1. [Use case diagram](#1-use-case-diagram)
2. [Architecture](#2-architecture)
3. [Workflow: recording a sale](#3-workflow-recording-a-sale)
4. [Workflow: importing products from CSV](#4-workflow-importing-products-from-csv)
5. [Sequence: recording a sale](#5-sequence-recording-a-sale)
6. [Class diagram](#6-class-diagram)

## 1. Use case diagram

Two actors use the system. Staff can sign in, record sales, add stock and see products; the owner can do everything staff can, plus manage products, import and export data, see the dashboard and create staff accounts. Permissions are enforced by the `login_required` and `owner_required` decorators in `app/auth.py`.

```mermaid
flowchart LR
  owner(["👤 Shop owner"])
  staff(["👤 Shop staff"])
  subgraph sys["ShopTrack — The Koozie Corner"]
    direction TB
    uc1([Sign in / sign out])
    uc2([Record a sale])
    uc3([Register stock-in from supplier])
    uc4([View products and stock])
    uc5([Add and edit products])
    uc6([Import products from CSV])
    uc7([Export sales CSV / products JSON-LD])
    uc8([View dashboard and low-stock alerts])
    uc9([Create staff accounts])
    uc10([Create the owner account — first visit])
    uc11([Validate rows with SHACL])
  end
  staff --- uc1 & uc2 & uc3 & uc4
  owner --- uc1 & uc2 & uc3 & uc4
  owner --- uc5 & uc6 & uc7 & uc8 & uc9 & uc10
  uc2 -. "«include» check stock" .-> uc4
  uc6 -. "«include»" .-> uc11
```

![Use case diagram](diagram_usecase.png)

## 2. Architecture

A three-layer Flask application hosted on PythonAnywhere. The presentation layer is five blueprints with Jinja templates; business rules live in three service classes; data is kept in SQLite through SQLAlchemy models. Imported rows are validated with RDFLib and pySHACL; the dashboard chart is drawn with matplotlib.

```mermaid
flowchart TB
  user["📱 Browser on phone or laptop<br/>owner and staff"]
  subgraph host["PythonAnywhere — malakaasu.pythonanywhere.com"]
    subgraph web["Presentation — Flask blueprints + Jinja templates"]
      auth["auth<br/>sign-in, setup, staff<br/>login_required · owner_required"]
      products["products<br/>list, add, edit, stock-in"]
      sales["sales<br/>record, history, CSV export"]
      dash["dashboard<br/>totals, chart, alerts"]
      data["data<br/>CSV import, JSON-LD export"]
    end
    subgraph svc["Business logic — service classes"]
      ss["SaleService<br/>record_sale (one transaction)"]
      rs["ReportService<br/>weekly totals, best sellers, low stock"]
      is["ImportService<br/>read CSV (generator), validate, save"]
    end
    subgraph mdl["Data — SQLAlchemy models"]
      m["Product · StockMovement · Sale · SaleItem · User"]
    end
    db[("SQLite database")]
    libs["RDFLib + pySHACL<br/>SHACL shape, JSON-LD"]
    plot["matplotlib<br/>chart PNG"]
  end
  user -- HTTPS --> web
  products --> m
  sales --> ss
  dash --> rs
  dash --> plot
  data --> is
  is --> libs
  ss --> m
  rs --> m
  is --> m
  auth --> m
  m --> db
```

![Architecture](diagram_architecture.png)

## 3. Workflow: recording a sale

A sale is saved in one database transaction: if any item is short of stock, nothing is saved (story S4). Products at or below their reorder level appear in **Reorder now** on the dashboard (story S5).

```mermaid
flowchart TD
  a([Staff opens the Sales page]) --> b{Signed in?}
  b -- No --> c[Sign-in page] --> a
  b -- Yes --> d[Choose product and quantity, optional note]
  d --> e[Press Complete sale]
  e --> f{Quantity ≤ stock<br/>for every item?}
  f -- No --> g[Roll back: nothing saved<br/>show 'Not enough stock'] --> d
  f -- Yes --> h[Save Sale and SaleItems<br/>reduce stock — one transaction]
  h --> i[Show 'Sale recorded' and updated history]
  i --> j{Stock ≤ reorder level?}
  j -- Yes --> k[Product appears in<br/>Reorder now on the dashboard]
  j -- No --> l([Done])
  k --> l
```

![Workflow: recording a sale](diagram_workflow_sale.png)

## 4. Workflow: importing products from CSV

The owner's own spreadsheet columns are recognised (for example `Product, Price (SAR), Quantity`). Each row becomes a `schema:Product` node; the whole graph is validated once with pySHACL, and rows that break the shape are reported with their line number (story S7).

```mermaid
flowchart TD
  a([Owner saves the Excel sheet as CSV UTF-8]) --> b[Uploads it on the Import page]
  b --> c{Readable UTF-8 file<br/>with name, price and stock columns?<br/>e.g. Product, Price SAR, Quantity}
  c -- No --> d[Show what is missing; nothing saved] --> a
  c -- Yes --> e[Read rows one by one — generator]
  e --> f[Build one RDF graph:<br/>a schema:Product per row]
  f --> g[Validate the graph with pySHACL<br/>against the product shape]
  g --> h{Row conforms<br/>and name not repeated?}
  h -- No --> i[Add to Rejected rows<br/>with line number and reason]
  h -- Yes --> j{Product name exists?}
  j -- Yes --> k[Update price, reorder level, stock<br/>record CORRECTION movement]
  j -- No --> l[Create product<br/>record IN movement]
  i --> m[Commit valid rows]
  k --> m
  l --> m
  m --> n([Show: N added, N updated, N rejected])
```

![Workflow: importing products](diagram_workflow_import.png)

## 5. Sequence: recording a sale

```mermaid
sequenceDiagram
  actor Staff
  participant Page as Sales page
  participant Route as sales.record (Flask)
  participant SS as SaleService
  participant P as Product
  participant DB as SQLite
  Staff->>Page: choose product, quantity, press Complete sale
  Page->>Route: POST /sales/record
  Route->>SS: record_sale(items, note)
  loop each item
    SS->>DB: get Product
    SS->>P: remove_stock(qty)
    alt not enough stock
      P-->>SS: NotEnoughStockError
      SS->>DB: rollback
      SS-->>Route: error
      Route-->>Staff: redirect + "Not enough stock"
    end
  end
  SS->>DB: commit Sale + SaleItems + new stock
  SS-->>Route: sale
  Route-->>Staff: redirect + "Sale recorded successfully!"
```

![Sequence: recording a sale](diagram_sequence_sale.png)

## 6. Class diagram

```mermaid
classDiagram
  class Product {
    id: int
    name: str
    price: float
    stock: int
    reorder_level: int
    add_stock(qty)
    remove_stock(qty)
    needs_reorder() bool
  }
  class StockMovement {
    id: int
    quantity: int
    kind: IN | SALE | CORRECTION
    created_at: datetime
  }
  class Sale {
    id: int
    created_at: datetime
    total_amount: float
    note: str
    calculate_total() float
  }
  class SaleItem {
    quantity: int
    unit_price: float
    subtotal() float
  }
  class User {
    username: str
    role: OWNER | STAFF
    password_hash: str
    set_password(pw)
    check_password(pw) bool
    is_owner() bool
  }
  class SaleService {
    +record_sale(items, note)$
    +get_all_sales()$
  }
  class ReportService {
    +daily_totals()$
    +weekly_total()$
    +best_sellers()$
    +low_stock()$
  }
  class ImportService {
    +import_csv(text)$
    +export_jsonld()$
  }
  Product "1" --> "0..*" StockMovement
  Sale "1" *-- "1..*" SaleItem
  SaleItem "0..*" --> "1" Product
  SaleService ..> Sale
  SaleService ..> Product
  ReportService ..> Sale
  ReportService ..> Product
  ImportService ..> Product
  ImportService ..> StockMovement
```

![Class diagram](diagram_classes.png)
