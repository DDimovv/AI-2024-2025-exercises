students = {}

while True:
    data = input().strip()
    if data == "end":
        break

    # Use comma as the delimiter for splitting
    parts = data.split(",")
    if len(parts) != 7:
        print("Invalid input! Please enter: name,surname,index,subject,theory,practical,lab")
        continue

    # Unpacking input
    name, surname, index, subject, theory, practical, lab = parts

    # Convert scores to integers
    try:
        theory, practical, lab = int(theory), int(practical), int(lab)
    except ValueError:
        print("Invalid input! Scores must be numbers.")
        continue

    # Calculate total points
    total_points = theory + practical + lab

    # Determine grade
    if total_points <= 50:
        grade = 5
    elif total_points <= 60:
        grade = 6
    elif total_points <= 70:
        grade = 7
    elif total_points <= 80:
        grade = 8
    elif total_points <= 90:
        grade = 9
    else:
        grade = 10

    # Store student data
    key = f"{name} {surname} ({index})"
    if key not in students:
        students[key] = {}

    students[key][subject] = grade

# Print results
for student, subjects in students.items():
    print(student)
    for subject, grade in subjects.items():
        print(f"{subject}: {grade}")
