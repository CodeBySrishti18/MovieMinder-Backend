
from database import get_connection

mycon, cursor = get_connection()

def book_ticket():
    print()
    name = input("Enter the name of the movie: ")
    qry = "SELECT * FROM Movies WHERE M_name=%s"
    cursor.execute(qry, (name,))
    data = cursor.fetchone()
    if data is None:
        print("Movie not found!")
        return 
    
    (M_id, M_name, genre, language, duration, hall_no, time, date, price_normal, price_VIP, total_seats, seats_booked, rating, status) = data
    
    print(f"\nMovie Name: {M_name}\nGenre: {genre}\nLanguage: {language}\nDuration: {duration}")
    print(f"Date: {date}\nTime: {time}\nRating: {rating}\nStatus: {status}")
    print(f"Price (Normal): ₹{price_normal}, (VIP): ₹{price_VIP}")
    
    avail_seats = total_seats - seats_booked
    if avail_seats <= 0:
        print("Sorry! no seats available.")
        return
        
    print("Available seats =", avail_seats)
    s = int(input("How many seats do you want to book? "))
    if s > avail_seats:
        print("Not enough seats available!")
        return
        
    x = input("Which type of seat do you want to book? (normal/VIP): ")
    if x == "normal":
        amount = s * price_normal
    elif x == "VIP":
        amount = s * price_VIP
    else:
        print("Please enter a valid seat type")
        return
        
    print("Total Amount to pay = ₹", amount)
    print("\n1. Continue Booking\n2. Find another movie\n3. Exit")
    ch = int(input("Enter choice: "))
    
    if ch == 1:
        B_name = input("Please enter your name: ")
        Mob = int(input("Enter your mobile number: "))
        Email = input("Enter your email id: ")
        
        qry1 = "INSERT INTO Buyers(B_name, Mob_no, Email, M_id, seats, seat_type, total_amount) VALUES(%s,%s,%s,%s,%s,%s,%s)"
        cursor.execute(qry1, (B_name, Mob, Email, M_id, s, x, amount))
        
        qry2 = "UPDATE Movies SET seats_booked=%s WHERE M_id=%s"
        cursor.execute(qry2, (seats_booked + s, M_id))
        
        price = price_normal if x == "normal" else price_VIP
        
        cursor.execute("SELECT MAX(B_id) FROM Buyers")
        B_id = cursor.fetchone()[0]
        
        for _ in range(s):
            qry4 = "INSERT INTO Tickets (M_id, B_id, seat_type, price) VALUES(%s,%s,%s,%s)"
            cursor.execute(qry4, (M_id, B_id, x, price))
        
        mycon.commit()
        print("Booking done successfully!")
        details(B_id)
    elif ch == 2:
        search_movies()

def ask():
    print("\n1. Continue booking a ticket\n2. Search using other filter")
    ch = int(input("Enter your choice: "))
    if ch == 1: book_ticket()
    elif ch == 2: search_movies()

def print_criteria(x):
    print(f"Movie: {x[1]} | Genre: {x[2]} | Language: {x[3]} | Price: ₹{x[8]} | Rating: {x[12]}")

def search_movies():
    print("\nFilter movies by:\n1. Genre\n2. Language\n3. Duration (High to Low)\n4. Price (Low to High)\n5. Rating (High to Low)")
    ch = int(input("Enter choice: "))
    if ch == 1:
        g = input("Enter genre: ")
        cursor.execute("SELECT * FROM Movies WHERE genre=%s", (g,))
    elif ch == 2:
        l = input("Enter language: ")
        cursor.execute("SELECT * FROM Movies WHERE language=%s", (l,))
    elif ch == 3:
        cursor.execute("SELECT * FROM Movies ORDER BY duration DESC")
    elif ch == 4:
        cursor.execute("SELECT * FROM Movies ORDER BY price_normal")
    elif ch == 5:
        cursor.execute("SELECT * FROM Movies ORDER BY rating DESC")
    else:
        return

    data = cursor.fetchall()
    if not data:
        print("No movies matched the criteria")
        return
    for i in data: print_criteria(i)
    ask()

def details(B_id):
    qry = "SELECT t.T_id, b.B_id, m.M_id, M_name, genre, language, duration, hall_no, time, date, B_name FROM Movies m, Buyers b, Tickets t WHERE m.M_id=b.M_id AND b.B_id=t.B_id AND b.B_id=%s"
    cursor.execute(qry, (B_id,))
    data = cursor.fetchall()
    if not data:
        print("No Booking found!")
        return
    T1 = data[0]
    print(f"\n--- Booking Details ---\nBuyer ID: {T1[1]}\nName: {T1[10]}\nMovie: {T1[3]}\nHall No: {T1[7]}\nTime: {T1[8]} | Date: {T1[9]}")
    print("Ticket IDs: ", end="")
    for i in data: print(i[0], end=" , ")
    print("\n")

def cancel_ticket(B_id):
    cursor.execute("SELECT seats, M_id FROM Buyers WHERE B_id=%s", (B_id,))
    data = cursor.fetchone()
    if not data:
        print("No booking found!")
        return
    seats, M_id = data[0], data[1]
    cursor.execute("DELETE FROM Tickets WHERE B_id=%s", (B_id,))
    cursor.execute("DELETE FROM Buyers WHERE B_id=%s", (B_id,))
    cursor.execute("UPDATE Movies SET seats_booked=seats_booked-%s WHERE M_id=%s", (seats, M_id))
    mycon.commit()
    print("Cancellation successful!")