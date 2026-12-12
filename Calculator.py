import factorial_function
import superfactorial_function
import hyperfactorial_function
import double_factorial
import Hyper_operations

print("Read the Readme.txt file to get a short note on how to use this simple bloatless math program")

while True:
    a = input("Type normal for normal operations , type factorial for factorial operations, type hyper for hyper operations: ")
    if a == "normal":
        b = input("Choose the operation type + for addition, - for subtraction, x for multiplication, / for division: ")
        if b == "+":
            c = float(input("Number 1 to add: "))
            d = float(input("Number 2 to add: "))
            print("Answer", c + d)
        elif b == "-":
            e = float(input("Number 1 to subtract: "))
            f = float(input("Number 2 to subtract: "))
            print("Answer", e - f)
        elif b == "x":
            g = float(input("Number 1 to multiply: "))
            h = float(input("Number 2 to multiply: "))
            print("Answer", g * h)
        elif b == "/":
            i = float(input("Number 1 to divide: "))
            j = float(input("Number 2 to divide: "))
            print("Answer", i / j)
        else:
            print("Invalid operation or go to factorial functions for factorial or go to hyper operations for hyper operations")
    elif a == "hyper":
        m = input("Choose the hyper operation type ** for exponentiation, *** for tetration, **** for pentation: ")
        if m == "**":
            n = int(input("Base number: "))
            o = int(input("Power number: "))
            print("Answer", Hyper_operations.exponentiation(n,o))
        elif m == "***":
            p = int(input("base number: "))
            q = int(input("Height number: "))
            print("Answer",Hyper_operations.tetration(p,q))
        elif m == "****":
            r = int(input("Base number: "))
            s = int(input("Width number: "))
            print("Answer",Hyper_operations.pentation(r,s))
        else:
            print("Invalid operation go to normal or factorials")
    elif a == "factorial":
        t = input("Choose the factorial operation type ! for factorial, !! for double factorial , !!! for super factorial , !!!! for hyper factorial: " )
        if t == "!":
            u = int(input("Number: "))
            print("Answer", factorial_function.factorial(u))
        elif t == "!!":
            v = int(input("Number: "))
            print("Answer", double_factorial.double_factorial(v))
        elif t == "!!!":
            w = int(input("Number: "))
            print("Answer", superfactorial_function.superfactorial(w))
        elif t == "!!!!":
            x = int(input("Number: "))
            print("Answer", hyperfactorial_function.hyperfactorial(x))
        else:
            print("Invalid operation go to hyper or normal")
    else:
        print("That type of operation does not exist in this program")