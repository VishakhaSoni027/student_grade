"""name = input("enter the student name")
marks =[
    int(input("enter the first student marks")),
    int(input("enter the sec student marks")),
    int(input("enter the third student marks")),
    int(input("enter the fourth student marks")),
    int(input("enter the fifth student marks"))
]
marks_tuple  = tuple(marks)
total = sum(marks)
avg = total/5

if avg >=75:
    grade = "a"
elif avg >= 60:
    grade ="b"
elif avg >50:
    grade ="c"
else:
    grade = "fail"

student = {
    "student name is":name,
    "student marks is":marks,
    "student total marks is":total,
    "student avg marks is":avg,
    "student grade is":grade
}

uniq_marks =set(marks)
passed = avg >=50
student ["unique marks"] = uniq_marks
student["passed"] =passed
print(student)"""