from typing import List, Dict, Any, Optional

def calculate_total_cost(product:Dict[str,Any])->float:
    total_cost= product["price"]+product["shipping"]
    return total_cost

def find_matching_products(products:List[Dict[str,Any]],userProduct:str)->List[Dict[str,Any]]:
    matchingProduct=[product for product in products if userProduct.lower()==product['name'].lower()]
    return matchingProduct

def calculate_statistics(products:List[Dict[str,Any]])->Optional[Dict[str,Any]]:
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

def filter_by_budget(products:List[Dict[str,Any]],budget:float)->List[Dict[str,Any]]:
    affordable = [
        product for product in products
        if calculate_total_cost(product) <= budget
    ]
    
    ranked = sorted(
        affordable,
        key=lambda product: calculate_total_cost(product)
    )
    return ranked

def classify_prices(products:List[Dict[str,Any]])->Dict[str,List[Dict[str,Any]]]:
    statistics = calculate_statistics(products)

    if statistics is None:
        return {
            "below_average": [],
            "equal_average": [],
            "above_average": []
        }

    averageCost = round(statistics['average'], 2)

    belowAverage = [
        product for product in products
        if round(calculate_total_cost(product), 2) < averageCost
    ]

    equalAverage = [
        product for product in products
        if round(calculate_total_cost(product), 2) == averageCost
    ]

    aboveAverage = [
        product for product in products
        if round(calculate_total_cost(product), 2) > averageCost
    ]

    return {
        "below_average": belowAverage,
        "equal_average": equalAverage,
        "above_average": aboveAverage
    }

def rank_deals(products:List[Dict[str,Any]])->List[Dict[str,Any]]:
    statistics = calculate_statistics(products)

    if statistics is None:
        return []

    averageCost = statistics['average']

    listings = []

    for product in products:
        listing = product.copy()

        totalCost = calculate_total_cost(product)

        dealScore = (averageCost - totalCost) / averageCost * 100

        listing['total_cost'] = totalCost
        listing['deal_score'] = dealScore

        listings.append(listing)

    ranked = sorted(
        listings,
        key=lambda listing: listing['deal_score'],
        reverse=True
    )

    return ranked
