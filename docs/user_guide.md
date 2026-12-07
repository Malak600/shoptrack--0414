# ShopTrack — User Guide for The Koozie Corner

ShopTrack keeps the shop's products, stock and sales in one place. It works in any browser, on a phone, tablet or laptop.

**Address:** https://shoptrack.pythonanywhere.com

There are two kinds of account:

| Account | Can do |
|---|---|
| **Owner** | Everything: products, prices, stock, sales, dashboard, import, staff accounts |
| **Staff** | Record sales and add stock that arrives from suppliers |

---

## 1. Sign in

1. Open https://shoptrack.pythonanywhere.com
2. Type your **username** and **password** and press **Sign in**.
3. The owner lands on the **Dashboard**; staff land on **Sales**.

To sign out, press **Sign out** at the top of the page.

## 2. Put your products in (owner)

### All at once from Excel
1. In Excel, keep one row per product with these columns:
   `Product`, `Price (SAR)`, `Quantity` (and, if you like, `Reorder Level`).
   Names like `name`, `price`, `stock` also work.
2. Choose **File › Save as › CSV UTF-8 (.csv)**.
3. In ShopTrack: **Products › Import CSV › Choose file › Import**.
4. ShopTrack shows how many products were **added**, **updated** and **rejected**.
   Rejected rows are listed with their line number and the reason (for example "price must be a number greater than 0"). Fix those rows in Excel and import the file again; products that already exist are updated, not doubled.

### One at a time
**Products › Add product** › type the name, price and reorder level › **Save**.
A new product starts with stock 0; add its stock as in step 3.

**Reorder level** = the stock at which ShopTrack warns you. For example, reorder level 5 means: warn me when 5 or fewer are left.

To change a name, price or reorder level: **Products › Edit** next to the product.

## 3. Add stock from a supplier (owner and staff)

**Products** › find the product › type the number that arrived in the **Stock in** box › **Add**.
The stock goes up straight away and the change is recorded.

## 4. Record a sale (owner and staff)

1. Open **Sales**.
2. Choose the **product** and the **quantity**, and add a note if you like (for example "Cash").
3. Press **Complete Sale**.

The stock goes down by itself. If there is not enough stock, ShopTrack says **Not enough stock** and nothing is saved.

To download all sales for Excel: **Sales › Export to CSV**.

## 5. Check the shop (owner)

Open **Dashboard**:

- **Sales in the last 7 days** — the total in SAR
- **Low-stock alerts** — products at or below their reorder level: these are the ones to reorder
- **Daily sales** — a chart of the last 7 days
- **Top 5 products this week** — your best sellers

## 6. Give staff their own account (owner)

**Dashboard › Staff accounts** › type a username and a password (6 characters or more) › **Add staff**.
Give each staff member their own account. Staff cannot change prices, add products or see the dashboard.

## 7. Good to know

- Keep your password private; staff should not use the owner's account.
- A product cannot be deleted yet; if a product is no longer sold, leave its stock at 0.
- Prices and totals are in Saudi riyals (SAR).
- Questions or problems: contact Malak Alfakavi (team lead).
