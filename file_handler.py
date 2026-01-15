
def save_booking(details):
    try:
        with open("movie booking stystem/data/bookings.txt",'a') as file:
            file.write(f"{details}\n")
    except FileNotFoundError:
            print("file not found ") 


def read_data():
    try:
        with open("movie booking stystem/data/bookings.txt",'r') as file:
             data = file.readlines()
             return data
    except FileNotFoundError:
         print("file not found")
         return []
          