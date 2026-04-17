COMPANY = {
    "name": "NovaTech Electronics",
    "annual_revenue_usd": 1_200_000_000,
    "factories": [{"id": "F1", "location": "Chennai", "capacity_units_per_day": 800},
                  {"id": "F2", "location": "Penang",  "capacity_units_per_day": 600}],
    "products": {
        "NT-PRO-15": {"name": "NovaTech Pro 15", "price_usd": 1200, "margin_pct": 0.22},
        "NT-TAB-10": {"name": "NovaTech Tab 10", "price_usd":  650, "margin_pct": 0.19},
    },
}

BOM = {  # Bill of Materials per unit of NT-PRO-15
    "CPU-A1":    {"desc": "Intel Core Ultra 7",    "qty": 1,  "unit_cost": 320, "supplier": "SUP-01"},
    "RAM-16G":   {"desc": "16GB LPDDR5",           "qty": 2,  "unit_cost":  45, "supplier": "SUP-02"},
    "SSD-512":   {"desc": "512GB NVMe SSD",        "qty": 1,  "unit_cost":  60, "supplier": "SUP-02"},
    "DISP-156":  {"desc": "15.6 inch OLED panel",  "qty": 1,  "unit_cost": 180, "supplier": "SUP-03"},
    "BATT-72W":  {"desc": "72Wh Lithium battery",  "qty": 1,  "unit_cost":  38, "supplier": "SUP-04"},
    "CHASS-AL":  {"desc": "Aluminium chassis",     "qty": 1,  "unit_cost":  55, "supplier": "SUP-05"},
}

SUPPLIERS = {
    "SUP-01": {"name": "TaiwanChip Co",    "country": "Taiwan",  "lead_days": 45, "otd_pct": 88, "single_src": True},
    "SUP-02": {"name": "KoreaMemory Ltd",  "country": "S.Korea", "lead_days": 30, "otd_pct": 94, "single_src": False},
    "SUP-03": {"name": "ShanghaiDisplay",  "country": "China",   "lead_days": 28, "otd_pct": 91, "single_src": True},
    "SUP-04": {"name": "BangkokBattery",   "country": "Thailand","lead_days": 21, "otd_pct": 96, "single_src": False},
    "SUP-05": {"name": "MalaysiaMetal",    "country": "Malaysia","lead_days": 14, "otd_pct": 98, "single_src": False},
}

WAREHOUSE = {  # Current stock on hand
    "CPU-A1":   120,
    "RAM-16G":  800,
    "SSD-512":  350,
    "DISP-156":  90,
    "BATT-72W": 420,
    "CHASS-AL": 500,
    "NT-PRO-15-FG": 45,  # finished goods
}

CUSTOMERS = {
    "CUST-01": {"name": "GovTech Singapore", "tier": "A", "credit_limit": 5_000_000},
    "CUST-02": {"name": "EduNet India",      "tier": "B", "credit_limit": 2_000_000},
    "CUST-03": {"name": "RetailHub UAE",     "tier": "A", "credit_limit": 3_500_000},
}

LOGISTICS = {
    "air":  {"cost_per_kg": 8.5,  "transit_days": 2,  "co2_kg_per_kg": 0.85},
    "sea":  {"cost_per_kg": 0.6,  "transit_days": 18, "co2_kg_per_kg": 0.02},
    "road": {"cost_per_kg": 1.2,  "transit_days": 5,  "co2_kg_per_kg": 0.12},
}
