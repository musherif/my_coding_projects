subjects = 9
student_result = {}
while subjects > 0:
    subject = input("enetr a subject: ")
    sub_sco = int(input("what do u score: "))
    subjects -= 1
    student_result [subject] = sub_sco
student_name = input("""what's ur name: """)
print(f"{student_name} = {student_result}")