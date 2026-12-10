def userName(firstName, lastName, Year):
    Year = str(Year)
    Year = Year[-2:]
    firstName = firstName[0]

    return(f"{Year}{lastName}.{firstName}")

firstName = str(input("First Name: "))
lastName = str(input("Last Name: "))
Year = int(input ("Year joining: "))
print(userName(firstName, lastName, Year))
