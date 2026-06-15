name = input("Enter ur name:")
number = input("Enter ur number:")
contact = {}
contact[name] = number
while True:
    add = input("Add another contact? (y/n)")
    if add.lower() == "y":
        name = input("Enter ur name:")
        number = input("Enter ur number:")
        contact[name] = number
    else:
        print("Thank u have a good day!")
        print(contact)
        break
    
search_name = input("Enter the name to search:")
if search_name in contact:
    print(contact[search_name])
else:
    print("Not found")
    
    
delete_name = input("Enter name to delete: ")

if delete_name in contact:
    contact.pop(delete_name)
    print("Contact deleted")
    print(contact)
else:
    print("Contact not found")

    




