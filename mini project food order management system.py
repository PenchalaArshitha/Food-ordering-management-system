food_list=["Cake", "Mutan", "Panner", "Icecream"]
food_price={
    "Cake": 200,
    "Mutan": 350,
    "Panner": 250,
    "Icecream": 100
}
cart=[]
order_history=[]
while True:
    print("\n***** FOOD ORDERING SYSTEM *****")
    role = input("Login as (admin/user/exit): ").lower()
    if role == "exit":
        print("\nThank You! Visit Again.")
        break
    # ---------------- ADMIN ROLE ----------------
    elif role=="admin":
        while True:
            print("\n***** ADMIN MENU *****")
            print("1. View Menu")
            print("2. Add Food")
            print("3. Remove Food")
            print("4. Order History")
            print("5. Logout")
            choice=input("Enter your choice: ")
            if choice=="1":
                print("\nFood Menu")
                for i, food in enumerate(food_list, start=1):
                    print(i, ".", food, "- $", food_price[food])
            elif choice=="2":
                item=input("Enter food name: ").title()

                if item not in food_list:
                    price = int(input("Enter food price: "))
                    food_list.append(item)
                    food_price[item] = price
                    print("Food Added Successfully")
                else:
                    print("Food Already Exists")
            elif choice=="3":
                item = input("Enter food name to remove: ").title()
                if item in food_list:
                    food_list.remove(item)
                    del food_price[item]
                    print("Food Removed Successfully")
                else:
                    print("Food Not Found")
            elif choice=="4":
                print("\nOrder History")
                if not order_history:
                    print("No Orders Yet")
                else:
                    for i, order in enumerate(order_history, start=1):
                        print("Order", i, ":", ", ".join(order))
            elif choice=="5":
                print("Admin Logged Out")
                break
            else:
                print("Invalid Choice")
    # ---------------- USER ROLE ----------------
    elif role == "user":
        while True:
            print("\n***** USER MENU *****")
            print("1. View Menu")
            print("2. Add to Cart")
            print("3. View Cart")
            print("4. Place Order")
            print("5. Order History")
            print("6. Logout")
            choice=input("Enter your choice: ")
            if choice=="1":
                print("\nFood Menu")
                for i, food in enumerate(food_list, start=1):
                    print(i, ".", food, "- $", food_price[food])
            elif choice=="2":
                item = input("Enter food to add into cart: ").title()
                if item in food_list:
                    cart.append(item)
                    print("Added to Cart")
                else:
                    print("Food Not Available")

            elif choice=="3":
                print("\nYour Cart")
                if not cart:
                    print("Cart is Empty")
                else:
                    total=0
                    for item in cart:
                        print(item, "- $", food_price[item])
                        total+=food_price[item]
                    print("Current Total = $", total)
            elif choice=="4":
                if not cart:
                    print("Cart is Empty")
                else:
                    total=0
                    print("\n******** BILL ********")
                    for item in cart:
                        print(item, "- $", food_price[item])
                        total += food_price[item]
                    print("----------------------")
                    print("Total Bill = $", total)
                    print("----------------------")
                    order_history.append(cart.copy())
                    cart.clear()
                    print("Order Placed Successfully")
                    another=input("Do you want to order again? (yes/no): ").lower()
                    if another!="yes":
                        print("\nThank You! Visit Again.")
                        exit()
            elif choice=="5":
                print("\nOrder History")
                if not order_history:
                    print("No Orders Yet")
                else:
                    for i, order in enumerate(order_history, start=1):
                        print("Order", i, ":", ", ".join(order))
            elif choice=="6":
                print("User Logged Out")
                break
            else:
                print("Invalid Choice")
    else:
        print("Invalid Role! Please choose admin, user, or exit.")
