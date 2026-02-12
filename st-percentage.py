print("Student Grading System")
student_count=1
while student_count<=5:
    print(f"Student {student_count}")
    name = input("Your Full Name:")
    perc = eval(input("Percentage:"))
    if perc >=90:
        grade="A+"
        remark="wonderfull"
    elif perc>=80:
        grade="A"
        remark="good"
    elif perc>=70:
        grade="B+"
        remark="Fair"
    elif perc>=60:
        grade="B"
        remark="average"
    elif perc>=50:
        grade="C+"
        remark="normal"
    elif perc>=40:
        grade="C"
        remark="Poor performance"
    else:
        grade="F"
        remark="Fail"
    if perc>=75:
        if perc>=95:
            special="Topper Student! and eliible for 100% scolarship"
        else:
            special="Eligible for 50% scolarship"
    else:
         if perc>=60:
             special="work more,Efforts more!"
         else:
             special="practice regularly"
    print(f"\nDear {name}, Your Subjects:")
    subjects = ["Maths","Science","English"]            
    for subject in subjects:
        if subject == "Maths":
            sub_marks = perc+ 5 #extra marks for maths
        elif subject == "Science":
            sub_marks = perc - 2 #science 
        else:
            sub_marks = perc - 3 # english 
            
        # Nested if in for loop
        
        if sub_marks >100:
            sub_marks = 100
        elif sub_marks <0:
            sub_marks =0
            
        print(f"{subject} : {sub_marks}")
    print(f"\nResult for {name} \npercentage:{perc} \nGrade:{grade} \nRemarks:{remark} \nSpecial:{special}")
    student_count = student_count+1

    
        