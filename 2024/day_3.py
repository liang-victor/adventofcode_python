import re


def load_data(file):
    with open(f'input/{file}.txt') as f:
        data = f.read()
        return data


data = load_data("day_3_example")


def parse_operation(operation):
    return


def solve_p1(file):
    data = load_data(file)

    total = 0

    for x, y in re.findall(pattern="mul\((\d{1,3}),(\d{1,3})\)", string=data):
        total += int(x) * int(y)
    return total


def solve_p2(file):
    data = load_data(file)
    total = 0
    enabled = True

    for value in re.findall(pattern="mul\((\d{1,3}),(\d{1,3})\)|(do\(\))|(don\'t\(\))", string=data):
        match value:
            case (_, _, "do()", _):
                enabled = True
            case (_, _, _, "don't()"):
                enabled = False
            case (x, y, _, _):
                if enabled:
                    total += int(x) * int(y)
    return total


print(solve_p1("day_3_example"))
print(solve_p1("day_3"))
print(solve_p2("day_3_p2_example"))
print(solve_p2("day_3"))
