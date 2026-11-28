print("=== SECURE DATA INPUT ===")
name = input("Enter name: ")

limit = 30

if len(name) == 0:
    print("Name cannot be empty!")
elif len(name) > limit:
    print("Name is too long!")
    print("Maximum 30 characters allowed.")
else:
    print("Name saved successfully:", name)