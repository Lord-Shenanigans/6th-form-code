def taxcalc():

    income_w = (0)
    tax = (0)
    incometax = (0)
    incomechange = (0)
    a = 0
    a = incomechange
    incomechange = a
    totalincome = (0)
    tax_w = (0)
    incometax_w = (0)
    incomechange_w = (0)
    a = incomechange_w
    totalincome_w = (0)

    income_y = int(input("What is your yearly income? "))

    if income_y <= 12570:
        tax = 0

    elif income_y >= 12571 and income_y <= 50270:
        income_change = income_y - 12571
        tax = 0.2
        incometax = income_change * tax
        #print(incometax) Test outputs to ensure that the code works
        totalincome = income_y - incometax

    elif income_y >= 50271 and income_y <= 125140:
        income_change = income_y - 50271
        tax = 0.4
        incometax = income_change * tax
        #print(incometax) Test outputs to ensure that the code works
        incomebetween = 50271 - 12571
        #print(incomebetween)
        incometax += incomebetween * 0.2
        #print(incometax) Test outputs to ensure that the code works
        totalincome = income_y - incometax

    elif income_y >= 125140:
        tax = 0.45
        income_change = income_y - 125140
        incometax = income_change * tax
        #print(incometax) Test outputs to ensure that the code works
        incomebetween = 125140 - 50271
        #print(incomebetween) Test outputs to ensure that the code works
        incometax += incomebetween * 0.4
        #print(incometax) Test outputs to ensure that the code works
        incomebetween = 50271 - 12571
        #print(incomebetween) Test outputs to ensure that the code works
        incometax += incomebetween * 0.2
        #print(incometax) Test outputs to ensure that the code works
        totalincome = income_y - incometax

    print("Taxed income is" , incometax, "pounds.")
    print("Remaining income is", totalincome, "pounds.")
    #print(incometax + totalincome) Test outputs to ensure that the code works
    #print(incometax < totalincome) Test outputs to ensure that the code works

    income_w = income_y/52

    if income_w <= 242:
        tax_w = 0.00
        totalincome_w = income_w - incometax_w


    elif income_w >= 242.01 and income_w <= 967:
        tax_w = 0.08
        income_change_w = income_w - 242.01
        incometax_w = income_change_w * tax_w
        totalincome_w = income_w - incometax_w


    elif income_w > 967:
        tax_w = 0.02
        income_change_w = income_w - 967
        incometax_w = income_change_w * tax_w
        incomebetween_w = 967 - 242.01
        incometax_w += incomebetween_w * 0.08
        totalincome_w = income_w - incometax_w

    print("Total weekly income before insurance is", income_w, "pounds.")
    print("Income paid to National Insurane is", incometax_w, "pounds.")
    print("Remaining weekly income is", totalincome_w, "pounds.")
    return income_y, income_w
    #print(incometax_w + totalincome_w) Test outputs to ensure that the code works
    #print(incometax_w < totalincome_w) Test outputs to ensure that the code work
print(taxcalc())
