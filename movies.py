movies_details = {'KGF' : {'10.00am':{'seat':300,'price': 200}, '1.00pm':{'seat':300,'price': 200}},
                  'RRR' : {'1.00pm':{'seat':300,'price': 200}, '4.00pm': {'seat':300,'price':200}}}


def display_movie():
    for movie,time in movies_details.items():
        for s1 ,s2 in time.items():
                print(f"MovieName:{movie}")
                print(f"ShowTimes:{s1}")
                print(f"Avilabal_seats:{s2['seat']}")
                print(f"Price:{s2['price']}")
                print("------------------------------")
            
       
    
def movie_check(name,s_time,ticket):
     if name not in movies_details:
          return False
     elif s_time not in movies_details[name]:
          return False
     elif ticket < 0 or ticket >25:
          return False
     elif ticket > (movies_details[name][s_time]['seat']):
          return False
     else: 
          return True


def reduce_seat(name,s_time,ticket):
     if movie_check(name,s_time,ticket) == True:
        movies_details[name][s_time]['seat'] -= ticket
        
        
