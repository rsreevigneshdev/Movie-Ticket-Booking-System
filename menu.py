def menu():
    print("1.view Movies")
    print("2.book Ticket")
    print("3.view Booking Details")
    print("4.Exit")

    try:
        choice = int(input("Enter your choice: "))
        return choice
    except ValueError:
        return -1
        