with open("emai.txt", "r") as file:
    print("Email IDs found in the file:\n")
    for line in file:
        email = line.strip()
        if '@' in email and '.' in email:
            print(email)
