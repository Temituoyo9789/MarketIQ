from analytics import calculate_total_cost
from typing import List,Dict, Any,Optional


def create_listing(products:List[Dict[str,Any]], name:str, price:float, condition:str, marketplace:str, shipping:float)->Dict[str,Any]:

    newID = max(
        (product['id'] for product in products), default=0
    ) + 1

    newProduct = {
        "id": newID,
        "name": name,
        "price": price,
        "condition": condition,
        "marketplace": marketplace,
        "shipping": shipping
    }

    products.append(newProduct)

    return newProduct


def find_listing_by_id(products:List[Dict[str,Any]], listingID:int)->Optional[Dict[str,Any]]:

    for product in products:
        if product['id'] == listingID:
            return product

    return None


def update_listing(product:Dict[str,Any], field:str, value:Any)->Dict[str,Any]:

    allowedFields = [
        "name",
        "price",
        "condition",
        "marketplace",
        "shipping"
    ]

    if field not in allowedFields:
        raise ValueError("Invalid field selected.")

    product[field] = value

    return product


def delete_listing(products:List[Dict[str,Any]], listingID:int)->List[Dict[str,Any]]:

    return [
        product for product in products
        if product['id'] != listingID
    ]


def search_listings(products:List[Dict[str,Any]], query:str)->List[Dict[str,Any]]:

    query = query.strip().lower()

    if not query:
        return []

    matchingProducts = [
        product for product in products
        if query in product['name'].lower()
    ]

    ranked = sorted(
        matchingProducts,
        key=calculate_total_cost
    )

    return ranked