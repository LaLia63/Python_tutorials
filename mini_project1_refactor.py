def show_welcome_msg():
    print("Welcome to Larvendar Cafe")
    print("=" * 30)
    print("Hello Customer")
    print("=" * 30)
    print("""
        Available Menu
        
        1) Coffee
        2) Tea
        3) Smoothie
    """)

def main():
    base_price = 4.0
    cup_price = 1.0
    drink_type = input("Enter your drink type (1, 2 or 3) : ").strip()
    drink_type = int(drink_type)

    if drink_type == 1:
        print("""
            1) Hot
            2) Iced
            """)
        coffee_type = input("Enter your coffee type (Hot or Iced) : ").strip()
        drink_type = "Coffee"
        
        if coffee_type == "Hot":
            base_price = base_price + 0.5
        elif coffee_type == "Iced":
            base_price = base_price
        else:
            print("We just selected Hot Coffee for you.")
            base_price = base_price + 0.5
        
    elif drink_type == 2:
        print("""
            1) Black
            2) Matcha Milk
            """)
        coffee_type = input("Enter your coffee type (Black or Matcha Milk) : ").strip()
        drink_type = "Tea"
        
        if coffee_type == "Black":
            base_price = base_price
        elif coffee_type == "Matcha Milk":
            base_price = base_price + 3
        else:
            print("We just selected Black Tea for you.")
            base_price = base_price
        
    elif drink_type == 3:
        print("""
            1) Strawberry
            2) Mango
            """)
        coffee_type = input("Enter your coffee type (Strawberry or mango) : ").strip()
        drink_type = "Smoothie"
        
        if coffee_type == "Strawberry":
            base_price = base_price + 3
        elif coffee_type == "Mango":
            base_price = base_price + 2
        else:
            print("We just selected Mango Smoothie for you.")
            base_price = base_price + 3

    else:
        print("We don't have that options!!")
        
    cup_size = input("Enter your cup size (small, medium or large) : ").strip()

    if cup_size == "small":
        cup_price = cup_price
    elif cup_size == "medium":
        cup_price = cup_price + 0.5
    elif cup_size == "large":
        cup_price = cup_price + 1
    else:
        print("We don't have that options!")
        print("We just selected small size for you.")
        cup_price = cup_price

    total_price = base_price + cup_price
    print("=" * 30)
    print("=== YOUR ORDER SUMMARY ===")
    print("=" * 30)
    print("-" * 20)
    print("--- YOUR ORDER ---")
    print(f"Item - {coffee_type} {drink_type}")
    print(f"Size - {cup_size}")
    print("-" * 30)
    print(f"TOTAL - ${total_price}")
    print("-" * 20)
    print("=" * 30)

try:
    show_welcome_msg()
    main()
except Exception:
    print("We don't have any other program!")
    print("Please RESTART the Program")
    exit(1)