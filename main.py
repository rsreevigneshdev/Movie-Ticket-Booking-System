import menu 
import movies
import file_handler
import booking

while True:
    choice = menu.menu()

    if choice == 1:
        movies.display_movie()
    elif choice == 2:
        book = booking.booking()
        if book is not None:
          file_handler.save_booking(book)
        else:
            print("Data is None")
    elif choice == 3:
        datas = file_handler.read_data()
        for data in datas :
            print(data)
    elif choice == 4:
        break
    else :
        print("please enter a vaild option 1-4 ")

    

