n=input()
if int(n)>=200 and int(n) <= 900:
    check = (n[0]=="5" or n[1]=="5" or n[2] == "5")
    if check:
        print("not valid")
    else:
        print("valid")