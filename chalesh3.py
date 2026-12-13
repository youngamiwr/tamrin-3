#سیستم مدیریت نمرات؛ نام دانشجو کلید اصلی و دیکشنری دروس مقدار آن است.


students = {
    "Ali": {
        "Math": 18,
        "Python": 20,
        "English": 16
    },

    "Reza": {
        "Math": 15,
        "Python": 17,
        "English": 19
    },

    "Sara": {
        "Math": 20,
        "Python": 19,
        "English": 18
    }
}

for name, grades in students.items():

    total = 0

    for subject, score in grades.items():
        total += score

    average = total / len(grades)

    print(name, "Average:", average)
