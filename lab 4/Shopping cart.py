cart = {
 "P001": {
 "name": "Keyboard",
 "price": 2500,
 "quantity": 2
 }
}
TAX_RATE = 0.16


def add_product(pid, name, price, quantity):
    if pid in cart:                                 
        return f"Error: Product {pid} already in cart. Use 'change quantity' instead."
    if price < 0 or quantity < 0:
        return "Error: Price and quantity must be non-negative"
    cart[pid] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }
    return f"Added '{name}' ({pid}) x{quantity}"


def remove_product(pid):
    if pid not in cart:
        return f"Error: Product {pid} not in cart"
    removed = cart.pop(pid)                        
    return f"Removed '{removed['name']}' ({pid})"


def change_quantity(pid, new_qty):
    if pid not in cart:
        return f"Error: Product {pid} not in cart"
    if new_qty < 0:
        return "Error: Quantity cannot be negative"
    if new_qty == 0:
        removed = cart.pop(pid)                    
        return f"Removed '{removed['name']}' ({pid}) (quantity set to 0)"
    cart[pid]["quantity"] = new_qty
    return f"Updated '{cart[pid]['name']}' quantity to {new_qty}"


def display_cart():
    if not cart:
        print("Cart is empty.")
        return
    print(f"\n{'ID':<8} {'Name':<18} {'Price':>10} {'Qty':>5} {'Line Total':>12}")
    print("-" * 60)
    for pid, item in cart.items():
        line = item["price"] * item["quantity"]
        print(f"{pid:<8} {item['name']:<18} "
              f"{item['price']:>10.2f} {item['quantity']:>5} {line:>12.2f}")
    print("-" * 60)
    print(f"{'Subtotal':<45} {subtotal():>12.2f}")


def subtotal():
    return sum(item["price"] * item["quantity"]
               for item in cart.values())


def tax(rate=TAX_RATE):
    return subtotal() * rate



def total(rate=TAX_RATE):
    return subtotal() + tax(rate)



def search_product(pid):
    if pid not in cart:
        print(f"Product {pid} not found in cart")
        return None
    item = cart[pid]
    print(f"\nFound: {item['name']} ({pid})")
    print(f"  Price:    {item['price']:.2f}")
    print(f"  Quantity: {item['quantity']}")
    print(f"  Line total: {item['price'] * item['quantity']:.2f}")
    return item


def search_by_name(fragment):
    """Optional: search by partial name (case-insensitive)."""
    frag = fragment.lower()
    matches = [(pid, item) for pid, item in cart.items()
               if frag in item["name"].lower()]
    if not matches:
        print(f"No products matching '{fragment}'")
        return
    print(f"\nMatches for '{fragment}':")
    for pid, item in matches:
        print(f"  {pid}: {item['name']} — {item['quantity']} x {item['price']:.2f}")



def menu():
    add_product("P001", "Keyboard", 2500.0, 2)
    add_product("P002", "Mouse", 1200.0, 1)

    while True:
        print("\n=== Shopping Cart ===")
        print("1. Add product        2. Remove product")
        print("3. Change quantity    4. Display cart")
        print("5. Subtotal           6. Tax")
        print("7. Total              8. Search product")
        print("9. Search by name     0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            pid = input("Product ID: ").strip()
            name = input("Name: ").strip()
            price = float(input("Price: "))
            qty = int(input("Quantity: "))
            print(add_product(pid, name, price, qty))

        elif choice == "2":
            print(remove_product(input("Product ID: ").strip()))

        elif choice == "3":
            pid = input("Product ID: ").strip()
            qty = int(input("New quantity: "))
            print(change_quantity(pid, qty))

        elif choice == "4":
            display_cart()

        elif choice == "5":
            print(f"Subtotal: {subtotal():.2f}")

        elif choice == "6":
            print(f"Tax ({TAX_RATE*100:.0f}%): {tax():.2f}")

        elif choice == "7":
            print(f"Total: {total():.2f}")

        elif choice == "8":
            search_product(input("Product ID: ").strip())

        elif choice == "9":
            search_by_name(input("Name fragment: ").strip())

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()