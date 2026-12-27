import csv
from analytics import calculate_total_cost


def save_analysis_report(product_name, statistics, filename="analysis.txt"):

    with open(filename, "w", encoding="utf-8") as file:
        file.write("MarketIQ Product Analysis\n")
        file.write("-" * 30 + "\n")
        file.write(f"Product: {product_name}\n")
        file.write(f"Matching listings: {statistics['count']}\n")
        file.write(f"Average total cost: ${statistics['average']:.2f}\n")
        file.write(f"Minimum total cost: ${statistics['minimum']:.2f}\n")
        file.write(f"Maximum total cost: ${statistics['maximum']:.2f}\n")
        file.write("-" * 30 + "\n")


def export_listings_csv(products, filename="market_export.csv"):

    fieldnames = [
        "id",
        "name",
        "price",
        "condition",
        "marketplace",
        "shipping",
        "total_cost"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for product in products:
            exportProduct = product.copy()

            exportProduct['price'] = f"{product['price']:.2f}"
            exportProduct['shipping'] = f"{product['shipping']:.2f}"
            exportProduct['total_cost'] = f"{calculate_total_cost(product):.2f}"

            writer.writerow(exportProduct)

    return len(products)