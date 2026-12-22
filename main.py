from pathlib import Path
import math

path=Path("prices.txt")

if not path.exists():
    path.touch()
    print("File created successfully!")
 
while True:
    print("\n Welcome to MarketIQ")
    print("1. Add a product price")
    print("2. View all prices")
    print("3. Analyze prices")
    print("4. Save analysis to file")
    print("5. Filter prices by budget")
    print("6. Classify prices by value")
    print("7. Rank the best deals")
    print("8. Exit")


    choice=input("Please enter choice: ")

    if (choice =="1"):

        while True:
            try:

                price=float(input("Enter price: "))
                if not math.isfinite(price) or price<=0:
                    raise ValueError("Price must be finite and greater than zero")
                break

            except ValueError as e:
                print(e)
                print("Please try again.")

        with open(path,"r") as file:
            content=file.read()
            
        #preventing duplicate new lines
        with open(path,"a") as file:
            if content and not content.endswith("\n"):
                file.write("\n")

            file.write(f"{price:.2f}\n")
        print("Price added successfully")

    elif (choice=="2"):
        try:

            with open(path,"r") as file:
                content=file.read()

            if not content.strip():
                print("No prices available")

            else:
                print(content)

        except FileNotFoundError:
            print("Error: file not found")

        except PermissionError:
            print("Permission denied")

    elif (choice=="3"):
        listline=[]
        try:
            with open(path,"r") as file:
                for line in file:

                    #Skips empty lines
                    if not line.strip():
                        continue
                    try:
                        price= float(line.strip())

                        if not math.isfinite(price) or price <= 0:
                            raise ValueError("Invalid Price")

                        listline.append(price)

                    except ValueError:
                        print(f"Warning: Skipping invalid price {line.strip()}")

            if not listline:
                print("No prices available.")

            else:
                averagePrice= sum(listline)/len(listline)
                maximumPrice= max(listline)
                minimumPrice= min(listline)
                length= len(listline)

                print(f"Average price: {averagePrice:.2f}")
                print(f"Maximum price: {maximumPrice:.2f}")
                print(f"Minimum price: {minimumPrice:.2f}")
                print("Total number of listings: ",length)
                 
        except FileNotFoundError:
            print("Error: Price file cannot be found")

        except PermissionError:
            print("Error: permission denied")

    elif (choice=="4"):
        listline=[]
        try:
            with open(path, "r") as file:
                for line in file:

                    if not line.strip():
                        continue

                    try:
                        price= float(line.strip())

                        if not math.isfinite(price) or price<=0:
                            raise ValueError("Invalid price")
                        
                        listline.append(price)

                    except ValueError:
                        print(f"Warning: Skipped invalid price {line.strip()}")
                    
            if not listline:
                print("No prices available.")

            else:
                averagePrice= sum(listline)/len(listline)
                maximumPrice= max(listline)
                minimumPrice= min(listline)
                length= len(listline)

                with open("analysis.txt", "w") as file:
                    file.write("Welcome to MarketIQ\n")
                    file.write(f"Total number of listings: {length}\n")
                    file.write(f"Average price: {averagePrice:.2f}\n")
                    file.write(f"Maximum price: {maximumPrice:.2f}\n")
                    file.write(f"minimum price: {minimumPrice:.2f}\n")
                print("Analysis saved successfully!")

        except FileNotFoundError:
            print("Error: Price file not found")

        except PermissionError:
            print("Error: Permission denied")

    elif (choice=="5"):
        listline=[]
        while True:
            try:
                budget=float(input("Please enter your maximum budget: "))

                if not math.isfinite(budget) or budget<=0:
                    raise ValueError("Budget must be a finite number bigger than 0")
                break
            except ValueError as e:
                print(e)
                print("Please try again")
        try:
            with open(path,"r") as file:
                for line in file:
                    if not line.strip():
                        continue
                    try:
                        price=float(line.strip())

                        if not math.isfinite(price) or price <=0:
                            raise ValueError("Invalid price")

                        listline.append(price)

                    except ValueError:
                        print(f"Warning: skipped invalid price: {line.strip()}")

            affordable =[price for price in listline if price<=budget]

            if not affordable:
                print("No prices in your selected budget")

            else:
                print("\n Prices in your selected budget: ")

                for price in affordable:
                    print(f"${price:.2f}")

                print(f"Total matching listings: {len(affordable)}")

        except FileNotFoundError:
            print("Error: Price file cannot be found.")

        except PermissionError:
            print("Error: Pernission denied")

        except OSError as e:
            print(e)
            
    elif (choice=="6"):
        listline=[]
        try:
            with open(path,"r") as file:

                for line in file:

                    if not line.strip():
                        continue

                    try:
                        price=float(line.strip())

                        if not math.isfinite(price) or price<=0:
                            raise ValueError("Price must be a finite number greater than 0")

                        listline.append(price)

                    except ValueError:
                        print(f"Warning: skipping invalid price {line.strip()}")

                if not listline:
                    print("No prices available")

                else:
                    averagePrice= sum(listline)/len(listline)
                    belowAverage=[price for price in listline if price< averagePrice]
                    equalAverage=[price for price in listline if price == averagePrice]
                    aboveAverage=[price for price in listline if price> averagePrice]

                    print(f"Average asking price: ${averagePrice:.2f}")
                    print("\n Below average: ")
                    print(belowAverage)
                    print("\n Equal to average: ")
                    print(equalAverage)
                    print("\n Above average: ")
                    print(aboveAverage)

        except FileNotFoundError:
            print("Error: Price file not found")

        except PermissionError:
            print("Error: permission denied")

        except OSError as e:
            print(e)    

    elif (choice=="7"):
        listline=[]
        try:
            with open(path, "r") as file:
                
                for line in file:

                    if not line.strip():
                        continue
                    try:
                        price=float(line.strip())

                        if not math.isfinite(price) or price<=0:
                            raise ValueError("Price must be a finite number greater than 0")

                        listline.append(price)

                    except ValueError:
                        print(f"Warning: Skipped invalid price {line.strip()}")
                        
                if not listline:
                    print("No prices available")

                else:
                    averageAskPrice= sum(listline)/len(listline)
                    listings=[{
                        "price":price,
                        "deal_score":(averageAskPrice-price)/averageAskPrice*100
                    }
                    for price in listline]

                    ranked=sorted(listings, key=lambda listing: listing["deal_score"], reverse=True)

                    print("\n MarketIQ deal rankings")
                    print(f"Average asking price: {averageAskPrice:.2f}")
                    print("----------------------------")

                    for rank, product in enumerate(ranked, start=1):
                        print(f"\nRank {rank}")
                        print(f"Price: ${product['price']:.2f}")
                        print(f"Deal score: {product['deal_score']:.2f}%")

        except FileNotFoundError:
            print("Error: Price file not found")

        except PermissionError:
            print("Error: Permission denied")

        except OSError as e:
            print(e)



    elif (choice=="8"):
        print("Thank you for using MarketIQ")
        break

    else:
        print("Invalid choice, please try again")


