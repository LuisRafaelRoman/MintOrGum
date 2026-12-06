
print("=== Freshener Buddy ===")


def mint_gum_system():

    # Choose your brand
    while True:
        print("\nPlease choose your brand below:")
        print("1. Mentos")
        print("2. Doublemint")
        print("3. Others")

        brand_choice = input("Enter 1-3: ").strip()

        if brand_choice == "1":
            brand = "Mentos"
            break
        elif brand_choice == "2":
            brand = "Doublemint"
            break
        elif brand_choice == "3":
            brand = input("Enter your brand: ").strip()
            if brand:
                break
            print("Brand cannot be empty.")
        else:
            print("Invalid choice. Please try again.")

    # Choose your product type
    while True:
        print("\nChoose your product type:")
        print("1. Sugarfree Mint")
        print("2. Sugarfree Gum")

        product_choice = input("Enter 1 or 2: ").strip()

        if product_choice == "1":
            product = "Sugarfree Mints"
            break
        elif product_choice == "2":
            product = "Sugarfree Gum"
            break
        else:
            print("Invalid choice. Please try again.")

    # Choose your flavor
    while True:
        print("\nChoose your flavor:")
        print("1. Peppermint")
        print("2. Spearmint")
        print("3. Winterfrost")
        print("4. Fruity")
        print("5. Others")

        flavor_choice = input("Please enter 1-5: ").strip()

        if flavor_choice == "1":
            flavor = "Peppermint"
            break
        elif flavor_choice == "2":
            flavor = "Spearmint"
            break
        elif flavor_choice == "3":
            flavor = "Winterfrost"
            break
        elif flavor_choice == "4":
            fruity_flavor = input("Enter fruity flavor: ").strip()
            if fruity_flavor:
                flavor = f"Fruity Mint ({fruity_flavor})"
                break
            print("Flavor cannot be empty.")
        elif flavor_choice == "5":
            flavor = input("Enter other flavor: ").strip()
            if flavor:
                break
            print("Flavor cannot be empty.")
        else:
            print("Invalid choice. Please try again.")

    # Container size selection
    container_size = None

    if brand == "Doublemint" and product == "Sugarfree Gum":
        while True:
            print("\nChoose your container size:")
            print("1. Small Pocket Container")
            print("2. Regular Pocket Container")
            print("3. Bag Size Bottle Container")

            size_choice = input("Enter 1-3: ").strip()

            if size_choice == "1":
                container_size = "Small or Nano Pocket Container"
                break
            elif size_choice == "2":
                container_size = "Regular Pocket Container"
                break
            elif size_choice == "3":
                container_size = "Bag Size Bottle Container"
                break
            else:
                print("Invalid choice. Please try again.")

    # Gum type selection
    gum_type = None

    if product == "Sugarfree Gum":
        while True:
            print("\nChoose your gum type:")
            print("1. Pellets")
            print("2. Sticks")
            print("3. Pod")

            gum_choice = input("Enter 1-3: ").strip()

            if gum_choice == "1":
                gum_type = "Pellets"
                break
            elif gum_choice == "2":
                gum_type = "Sticks"
                break
            elif gum_choice == "3":
                gum_type = "Pod"
                break
            else:
                print("Invalid choice. Please try again.")

    # Quantity selection
    while True:
        try:
            quantity = int(input("\nEnter quantity: "))

            if quantity > 0:
                break
            else:
                print("Quantity must be at least 1.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Final product details
    print("\n========== Purchase Summary ==========")
    print(f"Brand: {brand}")
    print(f"Product: {product}")
    print(f"Flavor: {flavor}")

    if container_size:
        print(f"Container Size: {container_size}")

    if gum_type:
        print(f"Gum Type: {gum_type}")

    print(f"Quantity: {quantity}")
    print("======================================")
    print("Enjoy!!!\n")


# Main vending machine loop
while True:
    mint_gum_system()

    while True:
        again = input(
            "Would you like to buy again? (yes/no): "
        ).strip().lower()

        if again in ["yes", "y"]:
            break
        elif again in ["no", "n"]:
            print("\nThank you for using Freshener Buddy! Come again!")
            exit()
        else:
            print("Invalid response. Please enter yes or no.")
