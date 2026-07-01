# 📱 Samsung Store Dubai — Sales Dashboard

An interactive Streamlit dashboard for exploring 3 months of synthetic sales data
for a Samsung retail store in Dubai.

## Features
- KPI cards: total revenue, orders, units sold, average order value
- Revenue by product (bar chart)
- Orders by payment method (donut chart)
- Daily revenue trend (line chart)
- Monthly revenue (bar chart)
- Filterable, sortable data table with CSV export
- Sidebar filters: date range, product, payment method

## Project Structure
```
samsung-dubai-dashboard/
├── app.py                 # Main Streamlit app
├── requirements.txt        # Python dependencies
├── data/
│   └── samsung_store_dubai_sales.csv   # Sample synthetic dataset
└── README.md
```

## Run Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/samsung-dubai-dashboard.git
   cd samsung-dubai-dashboard
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:
   ```bash
   streamlit run app.py
   ```

5. Open the URL shown in the terminal (usually `http://localhost:8501`).

## Deploy to Streamlit Community Cloud

1. Push this repo to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, select this repository, branch `main`, and set the main file to `app.py`.
4. Click **Deploy**. Your dashboard will be live at a public URL within a minute.

## Data
The dataset (`data/samsung_store_dubai_sales.csv`) is **synthetic** and generated
for demonstration purposes only. Columns:

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Date of the order (YYYY-MM-DD) |
| Product_Name | Samsung product purchased |
| Quantity | Units purchased |
| Payment_Method | How the order was paid |
| Total_Amount_AED | Total order value in AED |

You can replace this file with your own data as long as the column names match,
or use the in-app uploader if the default file isn't found.

## License
MIT — free to use and modify.
