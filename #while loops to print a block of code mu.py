
students = {
    "ada": [80, 70, 90],
    "john": [40, 50, 45],
    "mary": [90, 85, 95]
}

for name, scores in students.items():
    total = 0

    for score in scores:
        total += score

    average = total / (score)

    if average >= 50:
        print(name + " passed with " + average)
    else:
        print(name + " failed")
