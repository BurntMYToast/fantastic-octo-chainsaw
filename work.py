
user_age = int(input("Enter your age: "))
def check_age(age):
    if age < 0:
        print("Age cannot be negative")
    else:
        if age < 13:
            print("You are a child")
        else:
            if age < 18:
                print("You are a teenager")
            else:
                if age < 65:
                    print("You are an adult")
                else:
                    print("You are a senior citizen")

check_age(user_age)