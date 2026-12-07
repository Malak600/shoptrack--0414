# ShopTrack — Test Report

**Project:** ShopTrack (SEN0414 Advanced Programming, 2026–2027 Fall)
**Customer:** Koozie Corner, Taif, Saudi Arabia
**Prepared by:** Raghd Alfakavi (test engineer, quality lead)
**Test run:** 7 December 2026 (first run 27 November 2026)

## 1. Summary

| | |
|---|---|
| Automated tests | **38** |
| Passed | **38** |
| Failed | 0 |
| Statement coverage of `app/` | **93 %** (537 statements, 38 not run) |
| Planned test cases from the proposal (TC for S1–S8) | **8 of 8 covered and passing** |
| Objective O2 (planned test cases passing, target ≥ 90 %) | **100 %** — met |

The single warning in the run comes from inside the rdflib library (`ConjunctiveGraph is deprecated`) and does not affect ShopTrack.

## 2. Test environment

| Item | Version |
|---|---|
| Python | 3.13 (local run); the live site runs Python 3.11 on PythonAnywhere, where the suite also passed on 23 Nov (32 tests at that time) |
| Flask / Flask-SQLAlchemy | 3.0.3 / 3.1.1 |
| pytest | 8.3.3 |
| rdflib / pySHACL | 7.6.0 / 0.40.2 |
| matplotlib | 3.11 |
| Database for tests | SQLite in memory, a fresh database for every test |

How to repeat the run:

```bash
pip install -r requirements.txt
pytest -v
# optional coverage
pip install coverage && coverage run --source=app -m pytest && coverage report
```

## 3. Planned test cases from the proposal

Each user story in the proposal has one planned test case. All eight are automated.

| Story | Planned test case (proposal) | Automated test | Result |
|---|---|---|---|
| S1 Add and edit products | Create "Tea 500g", price 85, reorder level 5; it is listed with stock 0 | `test_products.py::test_add_product_starts_with_stock_zero` | ✅ Pass |
| S2 Stock-in from supplier | Stock 4, add 10 → stock 14 and a stock movement is recorded | `test_products.py::test_stock_in_increases_stock_and_records_movement` | ✅ Pass |
| S3 Record a sale | Sale of two products; stock of each goes down | `test_sales.py::test_record_sale_deducts_stock_and_calculates_total` | ✅ Pass |
| S4 Refuse sales larger than stock | Stock 2, sale of 5 → refused, nothing saved | `test_sales.py::test_record_sale_insufficient_stock_rolls_back` | ✅ Pass |
| S5 Low-stock alerts | Stock 6, reorder level 5, sell 1 → product in alerts | `test_product.py::test_reorder_alert_at_reorder_level`, `test_dashboard.py::test_low_stock_lists_products_at_reorder_level` | ✅ Pass |
| S6 Weekly chart and best sellers | Weekly total and top 5 on seeded sales | `test_dashboard.py::test_weekly_total_ignores_older_sales`, `test_best_sellers_ordered_by_quantity` | ✅ Pass (see note) |
| S7 CSV import | 18 valid rows + 2 invalid (negative price, missing name) | `test_import.py::test_valid_rows_saved_invalid_rows_listed_with_line_and_reason` | ✅ Pass |
| S8 Staff permissions | Staff opens the edit-price page → refused | `test_auth.py::test_staff_cannot_edit_price` | ✅ Pass |

**Note on S6:** the proposal planned a fixture of 30 sales over 7 days. The automated tests use smaller fixtures (3–4 sales across 8 days) that check the same rules: only the last 7 days count, days without sales show 0, and products are ordered by quantity sold.

## 4. Test scenarios from the Goal section

| Scenario | Given / When / Then | Automated test | Result |
|---|---|---|---|
| Nominal | Stock 10, staff sell 3 → sale saved, stock 7 | `test_product.py::test_sale_reduces_stock` | ✅ Pass |
| Rejection | Stock 2, sale of 5 → refused with "Not enough stock", nothing changes | `test_product.py::test_sale_larger_than_stock_is_refused`, `test_sales.py::test_record_sale_insufficient_stock_rolls_back` | ✅ Pass |
| Rejection | CSV row with negative price → rejected, shown with line number | `test_import.py::test_valid_rows_saved_invalid_rows_listed_with_line_and_reason` | ✅ Pass |
| Boundary | Reorder level 5, stock 6, sell 1 → appears in alerts | `test_product.py::test_reorder_alert_at_reorder_level` | ✅ Pass |
| Absent | No sales this week → dashboard shows 0.00 and an empty-state message, not an error | `test_dashboard.py::test_dashboard_empty_state` | ✅ Pass |

## 5. All automated tests

### Products and stock (`test_product.py`, `test_products.py`)
| Test | What it checks | Result |
|---|---|---|
| test_home_page_loads | The owner is sent from `/` to the dashboard | ✅ |
| test_home_page_needs_sign_in | `/` sends a visitor who is not signed in to the sign-in page | ✅ |
| test_sale_reduces_stock | `remove_stock(3)` on stock 10 leaves 7 | ✅ |
| test_sale_larger_than_stock_is_refused | `NotEnoughStockError` is raised and stock is unchanged | ✅ |
| test_reorder_alert_at_reorder_level | `needs_reorder()` is true when stock reaches the reorder level | ✅ |
| test_add_product_starts_with_stock_zero | A new product is saved and listed with stock 0 | ✅ |
| test_add_product_rejects_negative_price | A negative price returns 400 and saves nothing | ✅ |
| test_edit_product_changes_price_not_stock | Editing changes name, price and reorder level, but not stock | ✅ |
| test_stock_in_increases_stock_and_records_movement | Stock-in adds to stock and records an `IN` movement | ✅ |
| test_stock_in_rejects_zero | A stock-in of 0 is refused and nothing is recorded | ✅ |

### Sales (`test_sales.py`, `test_sales_export.py`)
| Test | What it checks | Result |
|---|---|---|
| test_record_sale_deducts_stock_and_calculates_total | Two-item sale: total 90.00, two sale items, both stocks reduced | ✅ |
| test_record_sale_insufficient_stock_rolls_back | If one item is short, the whole sale is rolled back | ✅ |
| test_record_empty_sale_raises_error | A sale with no items raises `EmptySaleError` | ✅ |
| test_sales_csv_export_has_header_and_one_row_per_sale | The CSV export downloads with the header and one row per sale, totals in SAR | ✅ |
| test_invalid_sale_form_shows_message_and_saves_nothing | A sale larger than stock through the page shows "Not enough stock" and changes nothing | ✅ |
| test_sales_page_shows_prices_in_sar | The sales page shows prices in SAR | ✅ |

### Dashboard (`test_dashboard.py`)
| Test | What it checks | Result |
|---|---|---|
| test_low_stock_lists_products_at_reorder_level | Products at or below their reorder level are listed, lowest stock first | ✅ |
| test_weekly_total_ignores_older_sales | Only the last 7 days count; 7 daily totals, oldest first | ✅ |
| test_best_sellers_ordered_by_quantity | Top products are ordered by quantity sold this week | ✅ |
| test_dashboard_empty_state | With no sales, the page shows 0.00 and an empty-state message | ✅ |
| test_chart_is_a_png | The chart URL returns a valid PNG image | ✅ |

### CSV import and JSON-LD export (`test_import.py`)
| Test | What it checks | Result |
|---|---|---|
| test_valid_rows_saved_invalid_rows_listed_with_line_and_reason | 18 rows saved; lines 20 and 21 rejected with the SHACL reason | ✅ |
| test_non_numeric_values_are_rejected | "abc" price, "two" stock and "1.5" stock are rejected | ✅ |
| test_existing_product_is_updated_and_stock_change_recorded | An existing name is updated; the stock change is recorded as a correction | ✅ |
| test_duplicate_name_in_file_is_rejected | A second row with the same name (any case) is rejected | ✅ |
| test_missing_column_is_a_file_error | A file without the `stock` column raises `ImportFileError` | ✅ |
| test_jsonld_export_uses_schema_org | The export uses schema.org terms and keeps value types when read back as RDF | ✅ |
| test_import_page_upload | Uploading a file on the import page shows the counts and rejected rows | ✅ |
| test_staff_cannot_import | Staff get 403 on the import page and the JSON-LD export | ✅ |
| test_customer_column_names_are_accepted | The customer's own headers `Product, Price (SAR), Quantity` import without editing | ✅ |
| test_reorder_level_column_alias | Other common headers (`Item`, `Unit Price`, `Qty`, `Reorder Level`) are recognised | ✅ |

### Sign-in and permissions (`test_auth.py`)
| Test | What it checks | Result |
|---|---|---|
| test_password_is_stored_as_hash | Passwords are stored as hashes and checked correctly | ✅ |
| test_first_visit_creates_owner_account | With no users, sign-in redirects to setup; setup creates the owner | ✅ |
| test_pages_need_sign_in | Products, sales and dashboard redirect to sign-in when not signed in | ✅ |
| test_wrong_password_is_refused | A wrong password returns 401 | ✅ |
| test_staff_cannot_edit_price | Staff get 403 on editing, adding products and the dashboard; the price is unchanged | ✅ |
| test_staff_can_sell_and_register_stock | Staff can open sales, register stock-in and record a sale | ✅ |
| test_owner_adds_staff_account | The owner creates a staff account with the staff role | ✅ |

## 6. Coverage by module

| Module | Coverage | Not covered |
|---|---|---|
| `services/import_service.py` | 99 % | — |
| `services/report_service.py` | 100 % | — |
| `services/sale_service.py` | 97 % | — |
| `models/*` | 94–100 % | — |
| `routes/dashboard.py`, `routes/main.py` | 100 % | — |
| `routes/products.py` | 88 % | a few form error branches (non-numeric price, 404 for unknown product) |
| `auth.py` | 81 % | sign-out, some setup and add-staff error messages |
| `routes/data.py` | 68 % | import page errors: no file chosen, a non-UTF-8 file, missing columns through the page |
| `routes/sales.py` | 97 % | — |
| **Total** | **93 %** | |

## 7. Known gaps and next steps

1. ~~Sales CSV export has no automated test.~~ **Closed on 7 Dec 2026:** `test_sales_export.py` now covers the export and the invalid-sale message.
2. Error branches of the import page (no file, non-UTF-8 file) are only checked through the service, not through the page.
3. **Found with the customer's data (7 Dec 2026):** the owner's real product file (30 products) uses the headers `Product, Price (SAR), Quantity`, which the first import rejected with "Missing column(s)". The import now recognises common header names; the owner's file imports all 30 products without editing, and two tests cover this.
4. **Acceptance with the customer is still to come:** the trial with Hiyam Yassin over a video call on the live site (`malakaasu.pythonanywhere.com`) is planned before 10 December 2026. Her feedback will be added to this report.

## 8. Conclusion

All 38 automated tests pass, every planned test case from the proposal (S1–S8) and every Given/When/Then scenario is covered, and statement coverage is 93 %. The application is ready for the customer trial.
