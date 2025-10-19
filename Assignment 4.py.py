
contacts = {
    "Ahmed": "01123667890",
    "Mona": "01072965576",
    "Sami": "011756455387"
}
print("Contacts:")
for name in contacts:
    print(name)
search_contact = input("Enter contact name: ")
if search_contact in contacts:
    print(f"{search_contact}'s phone number is {contacts[search_contact]}")
else:
    print(f"{search_contact} is not in contacts")
