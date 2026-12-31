import json
import csv

from storage import (
    initializeStorage, 
    load_products, 
    save_products)
from analytics import (
    calculate_total_cost,
    find_matching_products,
    calculate_statistics, filter_by_budget,
    classify_prices,rank_deals
)
from validation import (
    validate_text,
    validate_positive_number,
    validate_nonnegative_number,
    validate_listing_id
)
from listings import (
    create_listing,
    find_listing_by_id,
    update_listing,
    delete_listing,
    search_listings
)
from reports import (
    save_analysis_report,
    export_listings_csv
)
def main()->None:
    initializeStorage()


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

        if (choice == "1"):
            try:
                products = load_products()

                while True:
                    try:
                        name = validate_text(
                            input("Enter product name: "), "Product name"
                        )

                        price = validate_positive_number(
                            input("Enter price: "), "Price"
                        )

                        condition = validate_text(
                            input("Enter product condition: "), "Condition"
                        )

                        marketplace = validate_text(
                            input("Enter marketplace: "), "Marketplace"
                        )

                        shipping = validate_nonnegative_number(
                            input("Enter shipping price: "), "Shipping"
                        )

                        break

                    except ValueError as e:
                        print(e)
                        print("Please try again.")

                newProduct = create_listing(
                    products, name, price, condition, marketplace, shipping
                )

                save_products(products)

                print("\nProduct added successfully!")
                print(f"Listing ID: {newProduct['id']}")
                print(f"Total cost: ${calculate_total_cost(newProduct):.2f}")

            except FileNotFoundError:
                print("Error: Product file not found.")

            except PermissionError:
                print("Error: Permission denied.")

            except json.JSONDecodeError:
                print("Error: Invalid JSON format.")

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

                matchingProducts = find_matching_products(products, userProduct)

                statistics = calculate_statistics(matchingProducts)

                if not matchingProducts:
                    print("No product matches your search")

                else:
                    print("\n MarketIQ product analysis")
                    print("-"*30)
                    print(f"Product: {userProduct}")
                    print(f"Matching listings: {statistics['count']}")
                    print(f"Average total cost: {statistics['average']:.2f}")
                    print(f"Minimum total cost: {statistics['minimum']:.2f}")
                    print(f"Maximum total cost: {statistics['maximum']:.2f}")
                    print("-"*30)
                    print(f"Median total cost: ${statistics['median']:.2f}")
                    print(f"Standard deviation: ${statistics['standard_deviation']:.2f}")
                    print(f"25th percentile: ${statistics['q1']:.2f}")
                    print(f"75th percentile: ${statistics['q3']:.2f}")

                    print("\nPotential price outliers")
                    print("-" * 30)

                    outliers = detect_price_outliers(matchingProducts)

                    if len(matchingProducts) < 4:
                        print("Not enough listings for outlier detection.")

                    elif not outliers:
                        print("No price outliers detected.")

                    else:
                        for product in outliers:
                            print(f"Listing ID: {product['id']}")
                            print(f"Product: {product['name']}")
                            print(f"Marketplace: {product['marketplace']}")
                            print(f"Total cost: ${calculate_total_cost(product):.2f}")
                            print("-" * 30)

                        print(f"Total outliers: {len(outliers)}")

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
                    continue

                userProduct = input("Which product do you want to analyze? ").strip()

                matchingProducts = find_matching_products(products, userProduct)

                statistics = calculate_statistics(matchingProducts)

                if statistics is None:
                    print("No product matches your search.")

                else:
                    save_analysis_report(userProduct, statistics)

                    print("Analysis saved successfully to analysis.txt!")

            except FileNotFoundError:
                print("Error: Product file or report directory not found.")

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
                    continue

                while True:
                    try:
                        budget = validate_positive_number(
                            input("Enter maximum budget: "), "Budget"
                        )

                        break

                    except ValueError as e:
                        print(e)
                        print("Please try again.")

                ranked = filter_by_budget(products, budget)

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
                    continue

                userProduct = input("Enter product name: ").strip()

                matchingProducts = find_matching_products(products, userProduct)

                if not matchingProducts:
                    print("No products match your search.")
                    continue

                statistics = calculate_statistics(matchingProducts)
                averageCost = statistics['average']

                classification = classify_prices(matchingProducts)

                belowAverage = classification['below_average']
                equalAverage = classification['equal_average']
                aboveAverage = classification['above_average']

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
                    continue

                userProduct = input("Enter product name: ").strip()

                matchingProducts = find_matching_products(products, userProduct)

                if not matchingProducts:
                    print("No products match your search.")
                    continue

                statistics = calculate_statistics(matchingProducts)
                averageCost = statistics['average']

                ranked = rank_deals(matchingProducts)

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
                    print("No products available.")
                    continue

                userProduct = validate_text(
                    input("Enter product to search: "), "Search"
                )

                ranked = search_listings(products, userProduct)

                if not ranked:
                    print("No products matched your search.")

                else:
                    print("\nMarketIQ Search Results")
                    print("-" * 30)

                    for product in ranked:
                        print(f"Listing ID: {product['id']}")
                        print(f"Product: {product['name']}")
                        print(f"Price: ${product['price']:.2f}")
                        print(f"Condition: {product['condition']}")
                        print(f"Marketplace: {product['marketplace']}")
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

            except ValueError as e:
                print(e)

            except OSError as e:
                print(e)

        elif (choice == "9"):
            try:
                products = load_products()

                if not products:
                    print("No products available.")
                    continue

                listingID = validate_listing_id(
                    input("Enter listing ID: ")
                )

                selectedProduct = find_listing_by_id(products, listingID)

                if selectedProduct is None:
                    print("No listing matches that ID.")
                    continue

                print("\nCurrent listing information")
                print("-" * 30)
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
                    value = validate_text(
                        input("Enter new product name: "), "Product name"
                    )
                    field = "name"

                elif updateChoice == "2":
                    value = validate_positive_number(
                        input("Enter new price: "), "Price"
                    )
                    field = "price"

                elif updateChoice == "3":
                    value = validate_text(
                        input("Enter new condition: "), "Condition"
                    )
                    field = "condition"

                elif updateChoice == "4":
                    value = validate_text(
                        input("Enter new marketplace: "), "Marketplace"
                    )
                    field = "marketplace"

                elif updateChoice == "5":
                    value = validate_nonnegative_number(
                        input("Enter new shipping cost: "), "Shipping"
                    )
                    field = "shipping"

                elif updateChoice == "6":
                    print("Update cancelled.")
                    continue

                else:
                    print("Invalid choice.")
                    continue

                update_listing(selectedProduct, field, value)

                save_products(products)

                print("Listing updated successfully!")
                print(f"New total cost: ${calculate_total_cost(selectedProduct):.2f}")

            except FileNotFoundError:
                print("Error: Product file not found.")

            except PermissionError:
                print("Error: Permission denied.")

            except json.JSONDecodeError:
                print("Error: Invalid JSON format.")

            except ValueError as e:
                print(e)

            except OSError as e:
                print(e)

        elif (choice == "10"):
            try:
                products = load_products()

                if not products:
                    print("No products available.")
                    continue

                listingID = validate_listing_id(
                    input("Enter listing ID: ")
                )

                selectedProduct = find_listing_by_id(products, listingID)

                if selectedProduct is None:
                    print("No listing matches that ID.")
                    continue

                print("\nListing found:")
                print("-" * 30)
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

                    products = delete_listing(products, listingID)

                    save_products(products)

                    print("Listing deleted successfully!")
                    print(f"Remaining listings: {len(products)}")

                else:
                    print("Deletion cancelled.")

            except FileNotFoundError:
                print("Error: Product file not found.")

            except PermissionError:
                print("Error: Permission denied.")

            except json.JSONDecodeError:
                print("Error: Invalid JSON format.")

            except ValueError as e:
                print(e)

            except OSError as e:
                print(e)

        elif choice == "11":
            try:
                products = load_products()

                if not products:
                    print("No products available to export.")
                    continue

                totalExported = export_listings_csv(products)

                print("Products exported successfully!")
                print("File: market_export.csv")
                print(f"Total exported listings: {totalExported}")

            except FileNotFoundError:
                print("Error: Product file or export directory not found.")

            except PermissionError:
                print("Error: Permission denied.")

            except json.JSONDecodeError:
                print("Error: Invalid JSON format.")

            except OSError as e:
                print(e)

        elif (choice=="12"):
            print("Thank you for using MarketIQ")
            break

        else:
            print("Invalid choice, please try again")

if __name__=="__main__":
    main()
