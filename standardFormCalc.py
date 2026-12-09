def standardFormCalc(mantissa):
    #mantissa = float(input("input a value, no negative numbers please "))
    exponent = 0
    if mantissa > 0:
        while mantissa >= 10:
            mantissa = mantissa / 10
            exponent = exponent + 1
            print(mantissa)
            print(exponent)
        while mantissa < 1:
            mantissa = mantissa * 10
            exponent = exponent - 1
            print(mantissa)
            print(exponent)
    elif mantissa < 0:
        while mantissa <= -10:
            mantissa = mantissa / 10
            exponent = exponent + 1
            print(mantissa)
            print(exponent)
        while mantissa > -1:
            mantissa = mantissa * 10
            exponent = exponent - 1
            print(mantissa)
            print(exponent)
    else:
        mantissa = 0.0
        exponent = 0
        print(mantissa)
        print(exponent)
    return mantissa, "x10 ^" , exponent
x = standardFormCalc(float(input("Input a value ")))
print(x)
