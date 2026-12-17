
studentname = input("Enter student's name: ")

marks1 = int(input("Enter marks of subject 1: "))
marks2 = int(input("Enter marks of subject 2: "))
marks3 = int(input("Enter marks of subject 3: "))
marks4 = int(input("Enter marks of subject 4: "))
marks5 = int(input("Enter marks of subject 5: "))

perc = (marks1 + marks2 + marks3 + marks4 + marks5) / 5

print("Percentage of", studentname, "is", perc)

if perc >= 90 and perc <= 100:
    print("GRADE A")
elif perc >= 80:
    print("GRADE B")
elif perc >= 70:
    print("GRADE C")
elif perc >= 60:
    print("GRADE D")
elif perc >= 50:
    print("GRADE E")
else:
    print("GRADE F")
