import movies as m

def booking():
    m.display_movie()

    m_name = input("Enter the movie Name: ").upper().strip()
    s_time = input("Enter the Show Time: ").strip()
    try:
        no_seats = int(input("Enter the number of seats: "))
    except ValueError:
        print("invaild number")
        return
    
    
    if m.movie_check(m_name,s_time,no_seats) != True:
        print("missmatch in movie details")
        return
    else:
        m.reduce_seat(m_name,s_time,no_seats)
        total_price = no_seats * m.movies_details[m_name][s_time]['price']
        print("---------------------------------")
        print(f"Movie Name: {m_name}")
        print(f"Show Time: {s_time}")
        print(f"Seat Booked: {no_seats}")
        print(f"Total price: {total_price}")
        print("your Ticket is sucessfully booked🎉")
        print("-------------------------------------")

        booked_details = (f'"movie" :{m_name} | "show_time": {s_time} | "seat": {no_seats} | "price": {total_price}')

    return booked_details 
        
        
