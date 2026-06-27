try:
    age=int(input("enter your age:"))
    if age>=20 or age<=10:
        print("age is invalid")
    else:
        print("age is valid")
except ValueError:
    print("plese enter valid age")
except TypeError:
    print("worng input")