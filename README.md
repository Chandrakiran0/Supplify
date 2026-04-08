# Supplify
## Daily Inventory Control Tower

**Supplify** is a budget-constrained inventory exception and action recommendation system developed as an MBA final year project.

It helps procurement and inventory managers:
- calculate safety stock and reorder points
- identify reorder-critical SKUs
- prioritize items based on criticality and stock risk
- allocate limited procurement budget
- identify deferred A-class risks
- simulate disruption scenarios (demand, lead time, service level)

---

## Key Features

- Upload inventory dataset in Excel format (`.xlsx`)
- Enter available procurement budget
- Dynamic safety stock and reorder point calculation
- Daily action engine:
  - Immediate Expedite
  - Reorder This Week
  - Monitor Closely
  - No Action Needed
- Budget-constrained SKU prioritization
- Deferred critical risk visibility
- Scenario analysis:
  - Demand +20%
  - Lead Time +30%
  - Service Level Upgrade
- Download full processed Excel report
- Download demo input template

---

## Required Input Columns

Your uploaded Excel file must contain the following columns:

- `sku_id`
- `item_name`
- `avg_daily_demand`
- `demand_std_dev`
- `lead_time_days`
- `current_stock`
- `service_level`
- `unit_cost`
- `criticality_class`
- `supplier_name`
- `min_order_qty`

---

## How to Run Locally

1. Clone the repository or download the files
2. Open terminal in the project folder
3. Install dependencies:

```bash
pip install -r requirements.txt
