full_name=input("Enter your full name (First, Middle, Last):")
first,middle,last=full_name.split(",")
first=first.strip().title()
middle=middle.strip().title()
last=last.strip().title()
middle_initial=middle[slice(1)].upper()+"."
formatted_name=f"{last}, {first} {middle_initial}"
print("Formatted Name:",formatted_name)
