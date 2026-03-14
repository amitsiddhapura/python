
movies = { "Dr strange": "11:00am",
          "Border 2": "12:00pm",
          "Dhurandhar": "2:00pm",
          "Bhool Bhulaiya": "11:00pm"
          }

print("Following movies are playing right now")
for key in movies:
    print(key)

movie = input("Which movie do you want showtime for?\n")

showtime = movies.get(movie)

if showtime:
    print("show time for movie", movie, "is", showtime)
else:
    print(movie ,"is not playing right now.")
