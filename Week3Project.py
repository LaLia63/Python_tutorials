def welcome_msg():
    print("=" * 50)
    print("""
    WELCOME TO LARVENDAR CAFE
    """)
    print("=" * 50)

    print("""
                    DRINK MENU

        1. Coffee
        2. Tea
        3. Smoothie
        4. Matcha Drinks
        5. Milkshakes
        6. Fresh Juices
    """)
    print("=" * 50)

def order():
    while True:
        try:
            drink = int(input("Enter your drink type from 1 to 6 : ").strip())
        
            if drink >= 1 and drink <=6:
                break
            else:
                print("Invalid category! Please select from 1 to 6.")
        except ValueError:
            print("Please enter a valid number.")

    if drink == 1:
        print("""
    --------------- COFFEE MENU ---------------

    ID     Drink                  Price
    C01    Espresso               3,000 Ks
    C02    Americano              3,500 Ks
    C03    Latte                  4,500 Ks
    C04    Cappuccino             4,500 Ks
    C05    Mocha                  5,000 Ks
    C06    Caramel Macchiato      5,500 Ks

    -------------------------------------------
    """)

        while True:
            item = input("Enter your drink ID: ").strip()

            if item == "C01":
                selected = "Espresso"
                price = 3000
                break

            elif item == "C02":
                selected = "Americano"
                price = 3500
                break

            elif item == "C03":
                selected = "Latte"
                price = 4500
                break

            elif item == "C04":
                selected = "Cappuccino"
                price = 4500
                break

            elif item == "C05":
                selected = "Mocha"
                price = 5000
                break

            elif item == "C06":
                selected = "Caramel Macchiato"
                price = 5500
                break

            else:
                print("Invalid drink ID! Please try again.")

        print(f"\nSelected Drink: {selected}")
        print(f"Base Price: {price:,} Ks")

        while True:
            coffee_level = input(
                "\nHow would you like your coffee (Hot/Iced): "
            ).strip()

            if coffee_level == "Hot" or coffee_level == "Iced" or coffee_level == "hot" or coffee_level == "iced":
                break
            else:
                print("Please select Hot or Iced.")
        
    elif drink == 2:
        print("""
    --------------- TEA MENU ---------------

    ID     Drink                  Price
    T01    Green Tea              2,500 Ks
    T02    Milk Tea               3,000 Ks
    T03    Thai Milk Tea          3,500 Ks
    T04    Lemon Tea              3,000 Ks
    T05    Peach Tea              3,500 Ks
    T06    Honey Lemon Tea        4,000 Ks

    -------------------------------------------
    """)

        while True:
            item = input("Enter you drink ID : ").strip()
            if item == "T01":
                selected = "Green Tea"
                price = 2500
                break

            elif item == "T02":
                selected = "Milk Tea"
                price = 3000
                break

            elif item == "T03":
                selected = "Thai Milk Tea"
                price = 3500
                break

            elif item == "T04":
                selected = "Lemon Tea"
                price = 3000
                break

            elif item == "T05":
                selected = "Peach Tea"
                price = 3500
                break

            elif item == "T06":
                selected= "Honey Lemon Tea"
                price = 4000
                break

            else:
                print("Invalid drink ID! Please try again.")

        print(f"\nSelected Drink: {selected}")
        print(f"Base Price: {price:,} Ks")
        
    elif drink == 3:
        print("""
    --------------- SMOOTHIE MENU ---------------

    ID     Drink                  Price
    S01    Strawberry Smoothie    4,500 Ks
    S02    Mango Smoothie         4,500 Ks
    S03    Banana Smoothie        4,000 Ks
    S04    Avocado Smoothie       5,000 Ks
    S05    Blueberry Smoothie     5,500 Ks
    S06    Mixed Berry Smoothie   6,000 Ks

    -------------------------------------------
    """)

        while True:
            item = input("Enter you drink ID : ").strip()
            if item == "S01":
                selected = "Strawberry Smoothie"
                price = 4500
                break

            elif item == "S02":
                selected = "Mango Smoothie"
                price = 4500
                break

            elif item == "S03":
                selected = "Banana Smoothie"
                price = 4000
                break

            elif item == "S04":
                selected = "Avocado Smoothie"
                price = 5000
                break

            elif item == "S05":
                selected = "Blueberry Smoothie"
                price = 5500
                break

            elif item == "S06":
                selected= "Mixed Berry Smoothie"
                price = 6000
                break

            else:
                print("Invalid drink ID! Please try again.")
            
        print(f"\nSelected Drink: {selected}")
        print(f"Base Price: {price:,} Ks")
        
    elif drink == 4:
        print("""
    --------------- MATCHA MENU ---------------

    ID     Drink                  Price
    M01    Matcha Latte            5,000 Ks
    M02    Iced Matcha Latte       5,500 Ks
    M03    Strawberry Matcha       6,000 Ks
    M04    Matcha Frappe           6,500 Ks
    M05    Coconut Matcha          6,000 Ks
    M06    Vanilla Matcha          5,500 Ks

    -------------------------------------------
    """)

        while True:
            item = input("Enter you drink ID : ").strip()
            if item == "M01":
                selected = "Matcha Latte"
                price = 5000
                break

            elif item == "M02":
                selected = "Iced Matcha Latte"
                price = 5500
                break

            elif item == "M03":
                selected = "Strawberry Matcha"
                price = 6000
                break

            elif item == "M04":
                selected = "Matcha Frappe"
                price = 6500
                break

            elif item == "M05":
                selected = "Coconut Matcha"
                price = 6000
                break

            elif item == "M06":
                selected= "Vanilla Matcha"
                price = 5500
                break

            else:
                print("Invalid drink ID! Please try again.")

        print(f"\nSelected Drink: {selected}")
        print(f"Base Price: {price:,} Ks")
        
    elif drink == 5:
        print("""
    --------------- MILKSHAKE MENU ---------------

    ID     Drink                  Price
    MS01   Vanilla Milkshake      5,500 Ks
    MS02   Chocolate Milkshake    5,500 Ks
    MS03   Strawberry Milkshake   5,500 Ks
    MS04   Oreo Milkshake         6,000 Ks
    MS05   Caramel Milkshake      6,000 Ks
    MS06   Mango Milkshake        5,500 Ks

    -------------------------------------------
    """)

        while True:
            item = input("Enter you drink ID : ").strip()
            if item == "MS01":
                selected = "Vanilla Milkshake"
                price = 5500
                break

            elif item == "MS02":
                selected = "Chocolate Milkshake"
                price = 5500
                break

            elif item == "MS03":
                selected = "Strawberry Milkshake"
                price = 5500
                break

            elif item == "MS04":
                selected = "Oreo Milkshake"
                price = 6000
                break

            elif item == "MS05":
                selected = "Caramel Milkshake"
                price = 6000
                break

            elif item == "MS06":
                selected= "Mango Milkshake"
                price = 5500
                break

            else:
                print("Invalid drink ID! Please try again.")
            
        print(f"\nSelected Drink: {selected}")
        print(f"Base Price: {price:,} Ks")
        
    elif drink == 6:
        print("""
    --------------- JUICE MENU ---------------
    ID     Drink                  Price
    J01    Orange Juice            4,000 Ks
    J02    Watermelon Juice        3,500 Ks
    J03    Pineapple Juice         3,500 Ks
    J04    Apple Juice             4,500 Ks
    J05    Mango Juice             4,000 Ks
    J06    Lemon Juice             3,500 Ks

    -------------------------------------------
    """)

        while True:
            item = input("Enter you drink ID : ").strip()
            if item == "J01":
                selected = "Orange Juice"
                price = 4000
                break

            elif item == "J02":
                selected = "Watermelon Juice"
                price = 3500
                break

            elif item == "J03":
                selected = "Pineapple Juice"
                price = 3500
                break

            elif item == "J04":
                selected = "Apple Juice"
                price = 4500
                break

            elif item == "J05":
                selected = "Mango Juice"
                price = 4000
                break

            elif item == "J06":
                selected= "Lemon Juice"
                price = 3500
                break

            else:
                print("We don't have that options")
        else:
            print("We don't have that options")

        print(f"\nSelected Drink: {selected}")
        print(f"Base Price: {price:,} Ks")

    sugar_level = "N/A"

    if drink == 1 or drink == 2 or drink == 4:
        print("""
    --------------- SUGAR MENU ---------------

        0%     No Sugar
        25%    Less Sugar
        50%    Normal Sugar
        75%    Extra Sugar
        100%   Full Sugar

    -------------------------------------------
    """)

        while True:
            try:
                sugar_level = int(input("Enter your sugar level: ").strip())
                if (sugar_level == 0 or sugar_level == 25 or sugar_level == 50 or sugar_level == 75 or sugar_level == 100):
                    break
                else:
                    print("Invalid sugar level! Please try again.")
            except ValueError:
                print("Please enter a valid number.")
        
    print("""
            Preferred Size

        1. Small Size
        2. Medium Size (+1000 ks)
        3. Large Size  (+2000 ks)
    """)

    while True:
        try:
            cup_choice = int(
                input("Enter your cup size (1-3): ").strip()
            )

            if cup_choice == 1:
                cup_size = "Small"
                price = price
                break

            elif cup_choice == 2:
                cup_size = "Medium"
                price = price + 1000
                break

            elif cup_choice == 3:
                cup_size = "Large"
                price = price + 2000
                break

            else:
                print("Invalid cup size! Please select from 1 to 3.")

        except ValueError:
            print("Please enter a valid number.")
        
    while True:
        try:
            quantity = int(
                input("\nHow many cups would you like to order? ").strip()
            )

            if quantity > 0:
                break

            else:
                print("Quantity must be greater than zero.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    unit_price = price
    subtotal = unit_price * quantity
    discount = 0
    total = subtotal - discount

    print("=" * 50)
    print("""
                    LARVENDAR CAFE
                Thank You for Your Order!
    """)
    print("=" * 50)
    print(f"{'ITEM'}          {'SUGAR'}          {'SIZE'}          {'QTY'}           {'AMOUNT'}")
    print("-" * 50)
    print(f"{selected}       {sugar_level}%      {cup_size}       {quantity}        {subtotal:,} Ks")
    print("-" * 50)
    print(f"{'Subtotal'}                                                {subtotal:,} Ks")
    print(f"{'Discount'}                                                {discount:,} Ks")
    print("-" * 50)
    print(f"{'TOTAL'} {total:,} Ks")
    print("=" * 50)
    print("""
                    Thank You for Visiting!
                    Please Come Again!
    """)

try:
    welcome_msg()
    order()
except Exception:
    print("We don't have any other program!")
    print("Please RESTART the Program")
    exit(1)