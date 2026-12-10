school = ["AAAA", "BBBB", "CCCC", "DDDD"]
medal = [4, 7, 1, 3]
x = True
while x == True:
    result = int(input("Which school won the medal? 1 for " + school[0] + ". 2 for " + school[1] + ". 3 for " + school[2] + ". 4 for " + school[3] + ". And -1 for the current results. "))
    if result == 1:
        medal[0] += 1
    elif result == 2:
        medal[1] += 1
    elif result == 3:
        medal[2] += 1
    elif result == 4:
        medal[3] += 1
    elif result == -1:
        for i in range(3):
            print("School number", i+1, "School name", school[i], "Number of medals is", medal[i])
    else:
        print("Not valid input")
