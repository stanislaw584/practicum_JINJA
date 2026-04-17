from jinja2 import Environment, FileSystemLoader


def get_students_by_program(students, program):
    return [item for item in students if item["program"] == program]


def calculate_average_rate(program_students):
    sum_rate = 0
    count = 0

    for student in program_students:
        for subject in student["subjects"]:
            sum_rate = sum_rate + subject["rate"]
            count = count + 1

    if count == 0:
        return 0

    return round(sum_rate / count, 2)


def create_statistics(students, program):
    program_students = get_students_by_program(students, program)
    average_rate = calculate_average_rate(program_students)
    count_student = len(program_students)
    headers = ["Показатель", "Значение"]
    rows = []

    row1 = {}
    row1["Показатель"] = "Количество студентов"
    row1["Значение"] = count_student
    rows.append(row1)

    row2 = {}
    row2["Показатель"] = "Средняя успеваемость"
    row2["Значение"] = average_rate
    rows.append(row2)

    env = Environment(loader=FileSystemLoader("templates/"))
    template = env.get_template("statistics_templ.html")
    result_html = template.render(
        prog=program,
        headers=headers,
        rows=rows
    )

    f = open("HTML/statistics.html", "w", encoding="utf-8-sig")
    f.write(result_html)
    f.close()
