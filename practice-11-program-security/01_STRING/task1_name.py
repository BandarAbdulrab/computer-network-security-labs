print("=== STUDENT NAME INPUT ===")
name = input("Enter student name (max 25 characters): ").strip()

if len(name) == 0:
    print("ERROR: Name cannot be empty!")
elif len(name) > 25:
    print(f"ERROR: Name is too long ({len(name)} characters). Maximum 25 characters allowed!")
else:
    print("Name saved successfully:", name)
