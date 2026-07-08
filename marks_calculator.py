def add_students():

    name = input ("Enter your name: ")
    m1 = int(input("Enter you ICT Marks: "))
    m2 = int(input("Enter your Maths Marks: "))
    m3 = int(input("Enter your Functional English Marks: "))
    m4 = int(input("Enter your Civics Marks: "))
    m5 = int(input("Enter your Ideology Marks: "))
    m6 = int(input("Enter your Entrepreneutship Marks: "))

    students[name] = [m1, m2, m3, m4, m5, m6]

    total_marks= m1 + m2 + m3 + m4 + m5 + m6
    print("total_marks: ", total_marks, "for", name)
    average = total_marks / 6
    print("Average:", average)

    if average <= 100 and average >= 90:
        print("Congrats! Your grade is A+")
    elif average <= 90 and average >= 80:
        print("Congrats! Your grade is A")
    elif average <= 80 and average >= 70:
        print("Congrats! Your grade is B")
    elif average <= 70 and average >= 60:
        print("Good! Your grade is C")
    elif average <= 60 and average >= 50:
        print("Sorry, your grade is D")
    else:
        print("Sorry, you have failed.")

students = {}

def save_to_file():
    with open("students_results.txt", "w") as f:
        for name, marks in students.items():
            total = sum(marks)
            average = total / len(marks)
            f.write(f"name = {name} \n total marks = {total} \n average = {average}\n grade = {average}\n\n")

add_students()
save_to_file()