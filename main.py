from data import student
from rate import create_rate
from statistics import create_statistics


TARGET_PROGRAM = "Бизнес-информатика"


def main():
    create_rate(student, TARGET_PROGRAM)
    create_statistics(student, TARGET_PROGRAM)


if __name__ == "__main__":
    main()
