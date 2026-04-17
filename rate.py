from jinja2 import Environment, FileSystemLoader


def get_students_by_program(students, program):
    return [item for item in students if item["program"] == program]


def build_rate_table(students):
    if not students:
        return [], []

    headers = ["Имя"]
    for subject in students[0]["subjects"]:
        headers.append(subject["subject"])

    rows = []

    for student in students:
        row = {}
        row["Имя"] = student["name"]

        for subject in student["subjects"]:
            row[subject["subject"]] = subject["rate"]

        rows.append(row)

    return headers, rows


def create_rate(students, program):
    program_students = get_students_by_program(students, program)
    headers, rows = build_rate_table(program_students)

    env = Environment(loader=FileSystemLoader("templates/"))
    template = env.get_template("rate_templ.html")
    result_html = template.render(prog=program, headers=headers, rows=rows)

    f = open("HTML/rate.html", "w", encoding="utf-8-sig")
    f.write(result_html)
    f.close()
