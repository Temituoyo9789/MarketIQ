from analytics import calculate_total_cost


def create_listing(products, name, price, condition, marketplace, shipping):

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


def find_listing_by_id(products, listingID):

    for product in products:
        if product['id'] == listingID:
            return product

    return None


def update_listing(product, field, value):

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


def delete_listing(products, listingID):

    return [
        product for product in products
        if product['id'] != listingID
    ]


def search_listings(products, query):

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