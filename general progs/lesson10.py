email = input("enter your email:  ")
index = email.index("@")
username = email[:index]
domain = email[index:]
print(f"Your username is :{username}")
print(f"Your domain is : {domain}")
