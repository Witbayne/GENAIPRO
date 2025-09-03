#TO buy airtime

print("....................................buy your airtime...................................")
print("choose your network")
print("1. MTN")
print("2. GLO")
print("3. AIRTEL")

choice=input("enter your choice:")

if choice=="1":
    print("you have choosen MTN")
    print("1. #100\n""2.#200 \n")
    amount=input("enter amount:")
    if amount=="1":
        print ("you have bought #100 airtime")
    elif amount=="2":
        print("you have bought #200 airtime")
elif choice=="2":
    print ("you have choosen GLO")
    print("1. #100\n""2.#200 \n")
    amount=input("enter amount:")
    if amount=="1":
        print ("you have bought #100 airtime")
    elif amount=="2":
        print("you have bought #200 airtime")
elif choice=="3":
    print("you have choosen AIRTEL")
    print("1. #100\n""2.#200 \n")
    amount=input("enter amount:")
    if amount=="1":
        print ("you have bought #100 airtime")
    elif amount=="2":
        print("you have bought #200 airtime\n""............thank you  for patronizing us............")
    else :
        print("invalid amount")
        print ("invalid choice\n""......pls try again......")
    
