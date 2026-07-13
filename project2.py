Marks = [30,35,40,40,50,60,70,75,80,90,91,100,40,65,76,87,99,43,22,33]
print("Total number of students:",len(Marks))
print("Highest marks :",max(Marks))
print("Lowest marks :",min(Marks))
print("Average marks :",sum(Marks)/len(Marks))

passed = 0
failed = 0
for i in Marks:
    if i >=40:
        passed += 1
    else:
        failed += 1
print("Passed Student:",passed) 
print("Failed Student:",failed)   \

print("Students scored exactly 100 :",Marks.count(100))

pass_percentage = (passed/len(Marks)) * 100
print("Pass Percentage : ",pass_percentage,"%")

ascending = sorted(Marks)
descending = sorted(Marks,reverse = True)
print("Ascending Order :",ascending)
print("Descending Order :",descending)

print("Second Highest marks : ",descending[1])
print("Second Lowest marks :",ascending[1])

print("All Students Passed :",all(mark >= 40 for mark in Marks))
print("Any Students Passed :",any(mark <= 40 for mark in Marks))

checked =  int(input("Enter a marks to search : "))
if checked  in Marks:
    print(checked,"exists in the list.")
else:
    print(checked,"does not exist in the list.")

A = B = C = D = E = F = 0
for mark in Marks:
    if mark >=90:
        A += 1
    elif mark >=80:
        B += 1 
    elif mark >=70:
        C += 1
    elif mark >=60:
        D += 1
    elif mark >=40:
        E += 1
    else:
        F += 1
print("/nThe Grade Distribution:")
print("Grade A (>=90):", A,"Students")
print("Grade B (80-89):", B,"Students")
print("Grade C (70-79):", C,"Students")
print("Grade D (60-69):", D,"Students")
print("Grade E (40-59):", E,"Students")
print("Grade F (<40):", F,"Students")        
       