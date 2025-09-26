import csv
import numpy as np

def sales_analysis():
    with open("Updated_sales.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        sales = list(reader)

    ravenue = [float(row["Price Each"]) for row in sales if row["Price Each"].strip().replace('.', '', 1).isdigit()]
    print("Umumiy daromad: ", np.sum(ravenue))


    products = [row["Product"] for row in sales]
    unique_products = np.unique(products)

    max_product = None
    max_sales = 0
    for p in unique_products:
        total = np.sum([
            float(row["Price Each"])
            for row in sales
            if row["Product"] == p and row["Price Each"].strip().replace('.', '', 1).isdigit()
        ])
        if total > max_sales:
            max_sales = total
            max_product = p

    print("Eng ko‘p daromad keltirgan product:", max_product, "-", max_sales)

sales_analysis()