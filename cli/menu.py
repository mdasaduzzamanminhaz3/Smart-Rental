from services.property_service import PropertyService
from models.property import Property
from utils.id_generator import generate_id


def start_app():
    service = PropertyService()

    while True:
        print("\n***** Rental System ****")
        print("1. Add Property")
        print("2. View Properties")
        print("3. Exit")

        choice = input("Enter Your Choice : ")

        if choice == "1":
            title=input("Enter Your Property Title: ")
            location = input("Enter Your Property Location: ")
            rent = float(input("Rent: "))

            prop = Property(generate_id(),title,location,rent)
            service.add_property(prop)
            print("PROPERTY ADDED SUCCESSFULLY! THANK YOU.")
        
        elif choice=="2":
            properties = service.list_properties()

            if not properties:
                print("No properties found")
            else:
                for p in properties:
                    print(p)
        
        elif choice =="3":
            print("Thank You.\nGOOD BYE.\nSee You again!")
        else:
            print("Invalid Choice. Please Enter the valid choice between 1-3.")
