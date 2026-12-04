def average(scores: list[float]) -> float: 
    return sum(scores) / len(scores)


def add_average_to_students(students: list[dict]) -> None:
    for student in students:
        student["average"] = average(student["scores"])


def top_student(students: list[dict]) -> str:
    return max(students, key=lambda student: student["average"])["name"]


def passing_students(students: list[dict], threshold: float = 60) -> list[str]:
    return [student["name"] for student in students if student["average"] >= threshold]


def class_average(students: list[dict]) -> float:
    return average([student["average"] for student in students])


def print_report(students: list[dict]) -> None:
    print("Student Report")
    print("--------------")
    for student in students:
        name = student["name"]
        scores = student["scores"]
        avg = student["average"]
        print(f"{name}: Scores: {scores}, Average: {avg:.1f}")


def most_consistent_student(students: list[dict]) -> str:
    return min(students, key=lambda s: max(s["scores"]) - min(s["scores"]))["name"]


def main() -> None:
    # Sample data used to try out and test the functions above.
    # Your functions must work for this list AND any other list of
    # students in the same shape, don't hardcode names or values.
    students = [
        {"name": "Sara", "scores": [82, 91, 76]},
        {"name": "Ali", "scores": [65, 70, 72]},
        {"name": "Niloofar", "scores": [95, 89, 92]},
        {"name": "Reza", "scores": [40, 45, 50]},
        {"name": "Maryam", "scores": [50, 55, 57]},
    ]

    add_average_to_students(students)

    print_report(students)

    print()
    print("Class average:", round(class_average(students), 1))
    print("Top student:", top_student(students))
    print("Passing students:", passing_students(students))

    assert round(average([10, 20, 30]), 1) == 20.0
    assert all("average" in s for s in students)
    assert top_student(students) == "Niloofar"
    assert passing_students(students) == ["Sara", "Ali", "Niloofar"]

    # A second, differently-shaped class (different size, names, score
    # counts). If your functions above only work for `students`, they'll
    # break here, that's the point of this check.
    other_class = [
        {"name": "Amir", "scores": [30, 20]},
        {"name": "Hana", "scores": [100, 98, 97, 95]},
        {"name": "Kian", "scores": [61]},
        {"name": "Leila", "scores": [45, 50]},
    ]

    add_average_to_students(other_class)

    print()
    print_report(other_class)
    print("Class average:", round(class_average(other_class), 1))
    print("Top student:", top_student(other_class))
    print("Passing students:", passing_students(other_class))

    assert top_student(other_class) == "Hana"
    assert passing_students(other_class) == ["Hana", "Kian"]

    print("\nAll good!")


if __name__ == "__main__":
    main()
