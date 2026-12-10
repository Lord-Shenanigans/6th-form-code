def userName(firstName, lastName, Year):
    Year = str(Year)[-2:]
    firstName = firstName[0]
    lastName.capitalize()
    return(f"{Year}{lastName}.{firstName}")

users = [["John", "Smith",2020],["Amy", "Tees", 2026],["Williamson", "Junior",2020], ["Tiffany", "Toff", 84]]
user_ids = []

for x in range(len(users)):
    user = users[x]
    userName(user[0], user[1], user[2])
    user_ids.append(userName)
print(user_ids)
