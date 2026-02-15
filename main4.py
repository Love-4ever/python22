class Employee:


    def __init__(self):
        print("Employee hired😁😁👍🏻")

    def __del__(self):
        print("Unfortunately... Employee is... FIRED!!!😟😟")

def Create_obj():
    print("Looking for Employee🕵🏻")
    obj = Employee()
    print("Search ended...😟")
    return obj

print("Continued search😁😁")
obj = Create_obj
print("Once again... search ended😁😁... we found someone😃😃")