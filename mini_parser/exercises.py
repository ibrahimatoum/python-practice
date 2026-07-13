# Python practice exercises
# Worked in batches, from basic loops up to the patterns behind my auth log parser.
# Capstone parser lives in mini_parser/auth_parser.py


# ---------- Batch 1: loops and conditionals ----------

def fizzbuzz():
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print("fizzbuzz")
        elif i % 5 == 0:
            print("buzz")
        elif i % 3 == 0:
            print("fizz")
        else:
            print(i)


# ---------- Batch 2: lists, strings, files ----------

def filter_over_10():
    numbers = [4, 11, 8, 23, 16, 5, 42, 9]
    gt10 = []
    for num in numbers:
        if num > 10:
            gt10.append(num)

    print(gt10)


def palindrome_check():
    user_word = input("Write a palindrome: ")
    if user_word[::-1] == user_word:
        print("True Palindrome")
    else:
        print("False Palindrome")


def internal_ip_filter():
    ips = ["192.168.1.5", "10.0.0.3", "192.168.1.9", "172.16.0.2", "192.168.1.22"]

    for ip in ips:
        if ip.startswith("192.168"):
            print(ip)


def password_check():
    password = input("Write your password: ")

    if len(password) >= 8 and any(char.isdigit() for char in password):
        print("Strong Password")
    else:
        print("Weak Password")


def extract_from_log_line():
    line = "Jul 10 14:23:01 server sshd[1024]: Failed password for admin from 203.0.113.44"
    words = line.split()
    print(words[-1])   # source IP
    print(words[-3])   # username


def write_numbers_file():
    with open("numbers.txt", "w") as file:
        for i in range(1, 21):
            file.write(str(i) + "\n")


# ---------- Batch 3: functions with return ----------

def double(number):
    return number * 2


def is_even(number):
    if number % 2 == 0:
        return True
    return False


def password_verdicts():
    passwords = ["abc", "hunter2", "Longenough1", "12345678"]

    def strong_password(password):
        if len(password) >= 8 and any(char.isdigit() for char in password):
            return True
        return False

    for password in passwords:
        print(f"{password}: {strong_password(password)}")


# ---------- Batch 3: dictionaries ----------

def age_lookup():
    ages = {"omar": 34, "sarah": 28, "james": 41}

    def lookup(name):
        if name in ages:
            return ages[name]
        return "Not found"

    user_name = input("What is your name? ")
    print(lookup(user_name))


def print_all_ages():
    ages = {"omar": 34, "sarah": 28, "james": 41}

    for name, age in ages.items():
        print(f"{name} is {age}")


def build_people_dict():
    people = {}

    for i in range(1, 4):
        name = input(f"Person {i}'s name: ")
        age = int(input(f"Person {i}'s age: "))
        people[name] = age

    print(people)


def word_counter():
    words = ["ssh", "http", "ssh", "dns", "ssh", "http"]
    counts = {}

    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1

    print(counts)


def failed_login_counter():
    lines = [
        "Failed password for admin from 203.0.113.44",
        "Failed password for root from 198.51.100.7",
        "Failed password for admin from 203.0.113.44",
        "Failed password for guest from 192.0.2.146",
    ]

    usernames = []
    counts = {}

    for line in lines:
        words = line.split()
        usernames.append(words[-3])

    for user in usernames:
        if user in counts:
            counts[user] = counts[user] + 1
        else:
            counts[user] = 1

    print(counts)