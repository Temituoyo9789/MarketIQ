def calculate_total_cost(product):
    total_cost= product["price"]+product["shipping"]
    return total_cost

def find_matching_products(products,userProduct):
    matchingProduct=[product for product in products if userProduct.lower()==product['name'].lower()]
    return matchingProduct

def calculate_statistics(products):
    if not products:
        return None

    totalCosts = [
        calculate_total_cost(product)
        for product in products
    ]

    statistics = {
        "average": sum(totalCosts) / len(totalCosts),
        "minimum": min(totalCosts),
        "maximum": max(totalCosts),
        "count": len(totalCosts)
    }

    return statistics

def filter_by_budget(products,budget):
    affordable = [
        product for product in products
        if calculate_total_cost(product) <= budget
    ]
    
    ranked = sorted(
        affordable,
        key=lambda product: calculate_total_cost(product)
    )
    return ranked