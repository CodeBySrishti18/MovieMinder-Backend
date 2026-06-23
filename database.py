import mysql.connector as mysql

def get_connection():
    try:
    
        mycon = mysql.connect(
            host="127.0.0.1",
            user="root",
            passwd="admin"  
        )
        cursor = mycon.cursor()
        
        
        cursor.execute("CREATE DATABASE IF NOT EXISTS MovieMinder")
        cursor.execute("USE MovieMinder")
        
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS Movies ("
            "M_id varchar(10) primary key,"
            "M_name varchar(50) not null,"
            "genre varchar(50),"
            "language varchar(50),"
            "duration varchar(30),"
            "hall_no int(11),"
            "time time,"
            "date date,"
            "price_normal int(11),"
            "price_vip int(20),"
            "total_seats int(11),"
            "seats_booked int(11) default 0,"
            "rating decimal(3,1),"
            "status varchar(20) default 'running'"
            ")"
        )
        
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS Buyers("
            "B_id int Primary Key AUTO_INCREMENT,"
            "B_Name Varchar(50) Not null,"
            "Mob_no int, Email varchar(50),"
            "M_ID varchar(10),"
            "seats int, seat_type varchar(30), total_amount int,"
            "booking_time Timestamp Default Current_timestamp,"
            "Foreign key(M_Id) references Movies(M_Id)"
            ")"
        )
        
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS Tickets("
            "T_id int Primary key AUTO_INCREMENT,"
            "B_id int,"
            "M_id varchar(10),"
            "Price int,"
            "Seat_type varchar(50),"
            "Foreign key(B_id) references Buyers(B_id),"
            "Foreign key(M_id) references Movies(M_id)"
            ")"
        )
        mycon.commit()
        return mycon, cursor
        
    except mysql.Error as err:
        print(f"Database connection error: {err}")
        exit()