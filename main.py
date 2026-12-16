from pathlib import Path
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
    print("5. Exit")

    choice=input("Please enter choice: ")

    if (choice =="1"):
        price=input("Enter price: ")

        with open(path,"r") as file:
            content=file.read()
            
        #preventing duplicate new lines
        with open(path,"a") as file:
            if content and not content.endswith("\n"):
                file.write("\n")

            file.write(f"{price}\n")
        print("Price added successfully")

    elif (choice=="2"):
        with open(path,"r") as file:
            print(file.read())

    elif (choice=="3"):
        listline=[]
        with open(path,"r") as file:
            for line in file:
                price= float(line.strip())
                listline.append(price)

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

    elif (choice=="4"):
        listline=[]
        with open(path, "r") as file:
            for line in file:
                price= float(line.strip())
                listline.append(price)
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

    elif (choice=="5"):
        print("Thank you for using MarketIQ")
        break

    else:
        print("Invalid choice, please try again")


