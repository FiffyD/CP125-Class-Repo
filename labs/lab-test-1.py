#Programmer's Name : Fiffy Daphnye Laurian 
#Problem description
def enter_pin(correct_pin):
    attempt = 0
    pin = input("Enter PIN: ")

    while attempt < 2:
        if pin == correct_pin:
            print("Access granted")
            return 
        else :
            print("Wrong PIN")
            attempt = attempt + 1
            pin = input("Enter PIN: ")
    print("Account locked")

#Call login function
enter_pin("1234")