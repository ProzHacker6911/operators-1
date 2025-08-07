amount = int(input("Enter the amount: "))
note1 = amount // 100
note2 = (amount % 100) // 50
note3 = ((amount % 100)% 50)//10
print("number of 100 rupe note:",note1,"\n number of 50 rupe note:",note2,"\n number of 10 rupe note:",note3)