# Question 1
def greet_user(name, role):
    if role == "admin":
        print(f"Welcome Admin {name}")
    else:
        print(f"Hello {name}, enjoy your session.")

greet_user("Adam", "admin")
greet_user("Jack", "user")

# Question 2
def register_student(name, course, country="South Africa"):
    print(f"{name} is registered for {course} in {country}")

register_student("Adam", "Coding")
register_student(course="Coding", name="Adam")

# Question 3
def calculate_scores(score_1, score_2, score_3):
    total = score_1 + score_2 + score_3
    average = total / 3
    return total, average

total, average = calculate_scores(30, 20, 40)
print(f"The total is: {total}")
print(f"The average is: {average}")

# Question 4
def student_progress(student_name, score_1, score_2, score_3):
    def average_score():
        return (score_1 + score_2 + score_3) / 3
    average = average_score()
    return f"{student_name}'s average score is: {average}"

print(student_progress("Adam", 80, 90, 70))

# Question 5
def apply_to_list(lst, function):
    for item in lst:
        print(function(item))

apply_to_list([1, 2, 3, 4], lambda x: x * 2)
apply_to_list([1, 2, 3, 4], lambda x: x ** 2)

# Question 6
def describe_user(name, *hobbies):
    print(f"{name}'s hobbies are:")
    for hobbie in hobbies:
        print("- " + hobbie)

describe_user("Adam", "Gym", "Running", "Coding")



    





