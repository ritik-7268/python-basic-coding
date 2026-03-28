uid="@user2"
paswd="@userpass2"

while True:
    id=input("Enter the userid: ")
    pwd=input("Enter the password: ")
    if id==uid and pwd==paswd:
        print("User login success")
        break
    else:
        print("-----------------------------")
        print("\nEnter correct uid and pass\n")
        print("-----------------------------")
