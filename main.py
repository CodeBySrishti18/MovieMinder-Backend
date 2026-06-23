
import operations

print("Welcome To Our Theatre MOVIE MINDER!")
ans = "y"

while ans.lower() == "y":
    print("\n1. Book a ticket\n2. Search/Filter movies\n3. Fetch booking details\n4. Cancel ticket\n5. Exit")
    try:
        ch = int(input("Enter your choice (1-5): "))
        if ch == 1:
            operations.book_ticket()
        elif ch == 2:
            operations.search_movies()
        elif ch == 3:
            B_id = int(input("Enter your Buyer_Id: "))
            operations.details(B_id)
        elif ch == 4:
            B_id = int(input("Enter your Buyer Id: "))
            operations.cancel_ticket(B_id)
        elif ch == 5:
            print("Thanks for visiting us!")
            break
        else:
            print("Please enter a valid choice.")
    except ValueError:
        print("Invalid input! Please enter a number.")
        
    ans = input("\nDo you want to continue? (y/n): ")
else:
    print("Thanks for visiting us!")