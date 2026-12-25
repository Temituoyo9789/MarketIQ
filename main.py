from pathlib import Path
import math
import json
import csv

path=Path("products.json")

if not path.exists():
    with open(path,"w") as file:
        json.dump([],file,indent=4)
    print("File created successfully!")

def load_products():
    with open(path,"r") as file:
        products= json.load(file)
    return products

def save_products(products):
    with open(path,"w") as file:
        json.dump(products,file,indent=4)

def calculate_total_cost(product):
    total_cost= product["price"]+product["shipping"]
    return total_cost

while True:
    print("\n Welcome to MarketIQ")
    print("1. Add a product listing")
    print("2. View all products")
    print("3. Analyze product prizes")
    print("4. Save analysis to file")
    print("5. Filter products by budget")
    print("6. Classify products by value")
    print("7. Rank the best deals")
    print("8. Search products")
    print("9. Update a listing")
    print("10. Delete a listing")
    print("11. Export listings to CSV")
    print("12. Exit")


    choice=input("Please enter choice: ")

    if (choice =="1"):
        try:
            products=load_products()

            while True:
                try:
                    name=input("Enter product name: ").strip()
                    if not name:
                        raise ValueError("Name cannot be empty")

                    price=float(input("Enter price: "))
                    if not math.isfinite(price) or price<=0:
                        raise ValueError("Price must be finite and greater than 0.")

                    condition=input("Enter the condition of item: ")
                    if not condition:
                        raise ValueError("Condition cannot be empty.")

                    marketplace=input("Enter the marketplace: ")
                    if not marketplace:
                        raise ValueError("Marketplace cannot be empty")

                    shipping=float(input("Enter the shipping price:"))
                    if not math.isfinite(shipping) or shipping<0:
                        raise ValueError("Shipping must be finite and positive number.")
                    
                    break

                except ValueError as e:
                    print(e)
                    print("Please try again")

            newID=max((product["id"] for product in products), default=0)+1

            newProduct={
                "id": newID,
                "name": name,
                "price": price,
                "condition":condition,
                "marketplace":marketplace,
                "shipping":shipping
            }

            products.append(newProduct)
            save_products(products)

            total_Cost=calculate_total_cost(newProduct)

            print("\n product added successfully")
            print(f"Listing ID: {newID}")
            print(f"total cost: ${total_Cost:.2f}")

        except FileNotFoundError:
            print("Error: Products file not found")

        except PermissionError:
            print("Error: permission denied")

        except json.JSONDecodeError:
            print("Error: Invalid JSON file format")

        except OSError as e:
            print(e)                    

    elif (choice=="2"):
        try:
            print("MarketIQ all product listings\n")

            products=load_products()

            if not products:
                print("No products in the list")

            else:
                for product in products:
                    print(f"Listing ID: {product['id']}")
                    print("Product: ",product['name'])
                    print(f"Price: ${product['price']:.2f}")
                    print("Condition: ",product["condition"])
                    print("Marketplace: ",product["marketplace"])
                    print(f"Shipping: ${product['shipping']:.2f}")
                    print(f"Total cost: ${calculate_total_cost(product):.2f}")
                    print("-"*30)#makes it easier to display a new product listing

            print(f"Total listings: {len(products)}")
            
        except FileNotFoundError:
            print("Error: file not found")

        except PermissionError:
            print("Permission denied")

        except json.JSONDecodeError:
            print("Invalid JSON format")

        except OSError as e:
            print(e)

    elif (choice=="3"):
        try:
            products=load_products()

            if not products:
                print("No products availbale")
                continue

            userProduct=input("Which product do you want to analyze.")

            matchingProduct=[product for product in products if userProduct.lower()==product['name'].lower()]

            if not matchingProduct:
                print("No product matches your search")

            else:
                totalCosts=[calculate_total_cost(product) for product in matchingProduct]
                averageCost=sum(totalCosts)/len(totalCosts)
                minimumCost=min(totalCosts)
                maximumCost=max(totalCosts)

                print("\n MarketIQ product analysis")
                print("-"*30)
                print(f"Product: {userProduct}")
                print(f"Matching listings: {len(matchingProduct)}")
                print(f"Average total cost: {averageCost:.2f}")
                print(f"Minimum total cost: {minimumCost:.2f}")
                print(f"Maximum total cost: {maximumCost:.2f}")
                print("-"*30)

        except FileNotFoundError:
            print("Error: Product file not found.")

        except PermissionError:
            print("Error: Permission denied.")

        except json.JSONDecodeError:
            print("Invalid JSON file format.")

        except OSError as e:
            print(e)
            
    elif (choice == "4"):
        try:
            products = load_products()

            if not products:
                print("No products available.")

            else:
                userProduct = input("Which product do you want to analyze? ").strip()

                matchingProduct = [
                    product for product in products
                    if userProduct.lower() == product["name"].lower()
                ]

                if not matchingProduct:
                    print("No product matches your search.")

                else:
                    totalCosts = [
                        calculate_total_cost(product)
                        for product in matchingProduct
                    ]

                    averageCost = sum(totalCosts) / len(totalCosts)
                    minimumCost = min(totalCosts)
                    maximumCost = max(totalCosts)

                    with open("analysis.txt", "w") as file:
                        file.write("MarketIQ Product Analysis\n")
                        file.write("-" * 30 + "\n")
                        file.write(f"Product: {userProduct}\n")
                        file.write(f"Matching listings: {len(matchingProduct)}\n")
                        file.write(f"Average total cost: ${averageCost:.2f}\n")
                        file.write(f"Minimum total cost: ${minimumCost:.2f}\n")
                        file.write(f"Maximum total cost: ${maximumCost:.2f}\n")
                        file.write("-" * 30 + "\n")

                    print("Analysis saved successfully to analysis.txt!")

        except FileNotFoundError:
            print("Error: Product file not found.")

        except PermissionError:
            print("Error: Permission denied.")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format.")

        except OSError as e:
            print(e)

    elif (choice == "5"):
        try:
            products = load_products()

            if not products:
                print("No products available.")

            else:
                while True:
                    try:
                        budget = float(input("Enter maximum budget: "))

                        if not math.isfinite(budget) or budget <= 0:
                            raise ValueError("Budget must be positive and finite.")

                        break

                    except ValueError as e:
                        print(e)
                        print("Please try again.")

                affordable = [
                    product for product in products
                    if calculate_total_cost(product) <= budget
                ]

                ranked = sorted(
                    affordable,
                    key=lambda product: calculate_total_cost(product)
                )

                if not ranked:
                    print("No products within your budget.")

                else:
                    print("\nMarketIQ - Products Within Budget")
                    print("-" * 30)

                    for product in ranked:
                        print(f"Listing ID: {product['id']}")
                        print(f"Product: {product['name']}")
                        print(f"Condition: {product['condition']}")
                        print(f"Marketplace: {product['marketplace']}")
                        print(f"Price: ${product['price']:.2f}")
                        print(f"Shipping: ${product['shipping']:.2f}")
                        print(f"Total cost: ${calculate_total_cost(product):.2f}")
                        print("-" * 30)

                    print(f"Total matching listings: {len(ranked)}")

        except FileNotFoundError:
            print("Error: Product file not found.")

        except PermissionError:
            print("Error: Permission denied.")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format.")

        except OSError as e:
            print(e)
            
    elif (choice == "6"):
        try:
            products = load_products()

            if not products:
                print("No products available.")

            else:
                userProduct = input("Enter product name: ").strip()

                matchingProduct = [
                    product for product in products
                    if product["name"].lower() == userProduct.lower()
                ]

                if not matchingProduct:
                    print("No products match your search.")

                else:
                    totalCosts = [
                        calculate_total_cost(product)
                        for product in matchingProduct
                    ]

                    averageCost = sum(totalCosts) / len(totalCosts)
                    referenceCost = round(averageCost, 2)

                    belowAverage = [
                        product for product in matchingProduct
                        if round(calculate_total_cost(product), 2) < referenceCost
                    ]

                    equalAverage = [
                        product for product in matchingProduct
                        if round(calculate_total_cost(product), 2) == referenceCost
                    ]

                    aboveAverage = [
                        product for product in matchingProduct
                        if round(calculate_total_cost(product), 2) > referenceCost
                    ]

                    print("\nMarketIQ Price Classification")
                    print(f"Product: {userProduct}")
                    print(f"Average total cost: ${averageCost:.2f}")
                    print("-" * 30)

                    print("\nBelow average:")

                    if not belowAverage:
                        print("No matching listings.")
                    else:
                        for product in belowAverage:
                            print(f"Listing ID: {product['id']} | "
                                f"{product['marketplace']} | "
                                f"${calculate_total_cost(product):.2f}")

                    print(f"Total: {len(belowAverage)}")

                    print("\nEqual to average:")

                    if not equalAverage:
                        print("No matching listings.")
                    else:
                        for product in equalAverage:
                            print(f"Listing ID: {product['id']} | "
                                f"{product['marketplace']} | "
                                f"${calculate_total_cost(product):.2f}")

                    print(f"Total: {len(equalAverage)}")

                    print("\nAbove average:")

                    if not aboveAverage:
                        print("No matching listings.")
                    else:
                        for product in aboveAverage:
                            print(f"Listing ID: {product['id']} | "
                                f"{product['marketplace']} | "
                                f"${calculate_total_cost(product):.2f}")

                    print(f"Total: {len(aboveAverage)}")

        except FileNotFoundError:
            print("Error: Product file not found.")

        except PermissionError:
            print("Error: Permission denied.")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format.")

        except OSError as e:
            print(e)
            
    elif (choice == "7"):
        try:
            products = load_products()

            if not products:
                print("No products available.")

            else:
                userProduct = input("Enter product name: ").strip()

                matchingProduct = [
                    product for product in products
                    if product["name"].lower() == userProduct.lower()
                ]

                if not matchingProduct:
                    print("No products match your search.")

                else:
                    totalCosts = [
                        calculate_total_cost(product)
                        for product in matchingProduct
                    ]

                    averageCost = sum(totalCosts) / len(totalCosts)

                    listings = [
                        {
                            "id": product["id"],
                            "name": product["name"],
                            "price": product["price"],
                            "condition": product["condition"],
                            "marketplace": product["marketplace"],
                            "shipping": product["shipping"],
                            "total_cost": calculate_total_cost(product),
                            "deal_score": (
                                (averageCost - calculate_total_cost(product))
                                / averageCost * 100
                            )
                        }

                        for product in matchingProduct
                    ]

                    ranked = sorted(
                        listings,
                        key=lambda product: product["deal_score"],
                        reverse=True
                    )

                    print("\nMarketIQ Deal Rankings")
                    print(f"Product: {userProduct}")
                    print(f"Average total cost: ${averageCost:.2f}")
                    print("-" * 30)

                    for rank, product in enumerate(ranked, start=1):
                        print(f"Rank: {rank}")
                        print(f"Listing ID: {product['id']}")
                        print(f"Product: {product['name']}")
                        print(f"Condition: {product['condition']}")
                        print(f"Marketplace: {product['marketplace']}")
                        print(f"Price: ${product['price']:.2f}")
                        print(f"Shipping: ${product['shipping']:.2f}")
                        print(f"Total cost: ${product['total_cost']:.2f}")
                        print(f"Deal score: {product['deal_score']:.2f}%")
                        print("-" * 30)

                    print(f"Total ranked listings: {len(ranked)}")

        except FileNotFoundError:
            print("Error: Product file not found.")

        except PermissionError:
            print("Error: Permission denied.")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format.")

        except OSError as e:
            print(e)

    elif (choice == "8"):
        try:
            products = load_products()

            if not products:
                print("No products available")

            else:
                userProduct = input("Enter product to search: ").strip()

                if not userProduct:
                    print("Search cannot be empty")

                else:
                    matchingProducts = [
                        product for product in products
                        if userProduct.lower() in product['name'].lower()
                    ]

                    if not matchingProducts:
                        print("No products matched your search")

                    else:
                        ranked = sorted(
                            matchingProducts,
                            key=lambda product: calculate_total_cost(product)
                        )

                        print("\nMarketIQ Search Results")
                        print("---------------------------")

                        for product in ranked:
                            print(f"Listing ID: {product['id']}")
                            print(f"Product: {product['name']}")
                            print(f"Price: ${product['price']:.2f}")
                            print(f"Condition: {product['condition']}")
                            print(f"Marketplace: {product['marketplace']}")
                            print(f"Shipping: ${product['shipping']:.2f}")
                            print(f"Total cost: ${calculate_total_cost(product):.2f}")
                            print("---------------------------")

                        print(f"Total matching listings: {len(ranked)}")

        except FileNotFoundError:
            print("Error: Product file not found")

        except PermissionError:
            print("Error: Permission denied")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format")

        except OSError as e:
            print(e)

    elif (choice == "9"):
        try:
            products = load_products()

            if not products:
                print("No products available")
                continue

            listingID = int(input("Enter listing ID: "))

            selectedProduct = None

            for product in products:
                if product['id'] == listingID:
                    selectedProduct = product
                    break

            if selectedProduct is None:
                print("No listing matches that ID")
                continue

            print("\nCurrent listing information")
            print("---------------------------")
            print(f"Product: {selectedProduct['name']}")
            print(f"Price: ${selectedProduct['price']:.2f}")
            print(f"Condition: {selectedProduct['condition']}")
            print(f"Marketplace: {selectedProduct['marketplace']}")
            print(f"Shipping: ${selectedProduct['shipping']:.2f}")

            print("\nWhich field would you like to update?")
            print("1. Product name")
            print("2. Price")
            print("3. Condition")
            print("4. Marketplace")
            print("5. Shipping cost")
            print("6. Cancel")

            updateChoice = input("Enter choice: ")

            if updateChoice == "1":
                name = input("Enter new product name: ").strip()

                if not name:
                    raise ValueError("Product name cannot be empty")

                selectedProduct['name'] = name

            elif updateChoice == "2":
                price = float(input("Enter new price: "))

                if not math.isfinite(price) or price <= 0:
                    raise ValueError("Price must be finite and greater than zero")

                selectedProduct['price'] = price

            elif updateChoice == "3":
                condition = input("Enter new condition: ").strip()

                if not condition:
                    raise ValueError("Condition cannot be empty")

                selectedProduct['condition'] = condition

            elif updateChoice == "4":
                marketplace = input("Enter new marketplace: ").strip()

                if not marketplace:
                    raise ValueError("Marketplace cannot be empty")

                selectedProduct['marketplace'] = marketplace

            elif updateChoice == "5":
                shipping = float(input("Enter new shipping cost: "))

                if not math.isfinite(shipping) or shipping < 0:
                    raise ValueError("Shipping must be finite and non-negative")

                selectedProduct['shipping'] = shipping

            elif updateChoice == "6":
                print("Update cancelled")
                continue

            else:
                print("Invalid choice")
                continue

            save_products(products)

            print("Listing updated successfully!")
            print(f"New total cost: ${calculate_total_cost(selectedProduct):.2f}")

        except FileNotFoundError:
            print("Error: Product file not found")

        except PermissionError:
            print("Error: Permission denied")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format")

        except ValueError as e:
            print(e)

        except OSError as e:
            print(e)

    elif (choice == "10"):
        try:
            products = load_products()

            if not products:
                print("No products available")
                continue

            listingID = int(input("Enter listing ID: "))

            selectedProduct = None

            for product in products:
                if product['id'] == listingID:
                    selectedProduct = product
                    break

            if selectedProduct is None:
                print("No listing matches that ID")
                continue

            print("\nListing found:")
            print("---------------------------")
            print(f"Listing ID: {selectedProduct['id']}")
            print(f"Product: {selectedProduct['name']}")
            print(f"Price: ${selectedProduct['price']:.2f}")
            print(f"Condition: {selectedProduct['condition']}")
            print(f"Marketplace: {selectedProduct['marketplace']}")
            print(f"Shipping: ${selectedProduct['shipping']:.2f}")

            confirmation = input(
                "Are you sure you want to delete this listing? (y/n): "
            ).strip().lower()

            if confirmation == "y":

                products = [
                    product for product in products
                    if product['id'] != listingID
                ]

                save_products(products)

                print("Listing deleted successfully!")
                print(f"Remaining listings: {len(products)}")

            else:
                print("Deletion cancelled")

        except FileNotFoundError:
            print("Error: Product file not found")

        except PermissionError:
            print("Error: Permission denied")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format")

        except ValueError:
            print("Error: Listing ID must be an integer")

        except OSError as e:
            print(e)

    elif (choice == "11"):
        try:
            products = load_products()

            if not products:
                print("No products available to export")
                continue

            fieldnames = [
                "id",
                "name",
                "price",
                "condition",
                "marketplace",
                "shipping",
                "total_cost"
            ]

            with open("market_export.csv", "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)

                writer.writeheader()

                for product in products:
                    exportProduct = product.copy()

                    exportProduct['price'] = f"{product['price']:.2f}"
                    exportProduct['shipping'] = f"{product['shipping']:.2f}"
                    exportProduct['total_cost'] = f"{calculate_total_cost(product):.2f}"

                    writer.writerow(exportProduct)

            print("Products exported successfully!")
            print("File: market_export.csv")
            print(f"Total exported listings: {len(products)}")

        except FileNotFoundError:
            print("Error: Product file not found")

        except PermissionError:
            print("Error: Permission denied")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format")

        except OSError as e:
            print(e)

    elif (choice=="12"):
        print("Thank you for using MarketIQ")
        break

    else:
        print("Invalid choice, please try again")


