math = int(input("Enter the MARKS of math: "))
english = int(input("Enter the MARKS of english: "))
science = int(input("Enter the MARKS of science: "))
gp = int(input("Enter the MARKS of gp: "))
sst = int(input("Enter the MARKS of sst: "))
computer = int(input("Enter the MARKS of computer: "))
mep = int(input("Enter the MARKS of mep: "))
arabic = int(input("Enter the MARKS of arabic: "))
art = int(input("Enter the MARKS of art: "))
urdu = int(input("Enter the MARKS of urdu: "))
sum = math + english + science + gp + sst + computer + mep + arabic + art + urdu + 0
percentage = (sum/900)*100
print("The total PERCENTAGE is: ",percentage)