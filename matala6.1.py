num_stud=int(input("enter num of students:"))
i=0
min_grade=100
while i<=num_stud:
    grade=int(input("enter grade:"))
    if grade<0 or grade>100:
        print("grade is out of range")
    elif grade<min_grade:
        min_grade=grade
    i+=1
else:
    print('the lowest grade is:',min_grade)
