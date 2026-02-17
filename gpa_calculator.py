



def gpa_calculator(courses,credit_hour):
    x=sum(credit_hour)
    y=len(courses)
    
    if y>0:
        A=courses[0]*credit_hour[0]
    if y>1:
        A= A + courses[1]*credit_hour[1]
    if y>2:
        A= A + courses[2]*credit_hour[2] 
    if y>3:
        A= A + courses[3]*credit_hour[3]
    if y>4:
        A= A + courses[4]*credit_hour[4]
    if y>5:
        A= A + courses[5]*credit_hour[5]
    if y>6:
        A= A + courses[6]*credit_hour[6]
    if y>7:
        A= A + courses[7]*credit_hour[7]
        

    return A/x





def change(x):
    if x == "A+":
        G= 4
    if x == "A":
        G= 4
    if x == "A-":
        G= 3.75
    if x == "B+":
        G= 3.5
    if x == "B":
        G= 3
    if x == "B-":
        G= 2.75
    if x == "C+":
        G= 2.5
    if x == "C":
        G= 2
    if x == "C-":
        G= 1.75
    if x=="D":
        G= 1
    if x=="F":
        G= 0
    print(G)
    
