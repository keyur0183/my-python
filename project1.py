enquires = []

while True:
    print("college enquies system")
    print("1.  new enquires.. ")
    print("2.  view enquires..")
    print("3. exit ")


    try:
        choice = int(input("enter the choice "))
    except ValueError:
        print("invalid input , please enter the valid input")
        continue

    if choice == 1:
        name = input("enter your name")

        try:
            mobile_no = int(input("enter your mobile_no"))
        except ValueError :
            print("invalid input enter the only integer value")
            continue

        course = input("Enter your course")
        email = input("enter your email")

        enquires.append({
            "name":name,
            "mobile_no": mobile_no,
            "course":course,
            "email":email,

        
        })
        print("successfully added...")

    elif choice == 2:
        if len(enquires)== 0:
            print("no enquires found")
        else:
            for i in enquires:
                print("name", i["name"])
                print("mobile_no", i["mobile_no"])
                print("course",i["course"])
                print("email", i["email"])

    elif choice == 3:
        print("thankyou visiting website")

        


print("invalid input")


