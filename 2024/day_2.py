def load_data(file):
    with open(f'input/{file}.txt') as f:
        data = f.read().split('\n')
        data = [[int(n) for n in line.split()] for line in data]
        return data


def solve_p1(input):
    data = load_data(input)
    valid = [validate(sequence) for sequence in data]
    print(sum(valid))


def solve_p2(input):
    data = load_data(input)
    valid = [validate_v2(sequence) for sequence in data]
    print(sum(valid))


def solve_p2_brute_force(input):
    data = load_data(input)
    count = 0
    for sequence in data:
        brute_force_works = False
        if any([validate(sequence[:i] + sequence[i + 1:]) for i in range(len(sequence))]):
            count += 1
            brute_force_works = True

        v2_works = validate_v2(sequence)

        if brute_force_works != v2_works:
            print(brute_force_works, v2_works, sequence)

    print(count)


def within_limit(value):
    return 0 < abs(value) <= 3


def validate(sequence):
    deltas = [next_value - curr_value for curr_value, next_value in zip(sequence, sequence[1:])]

    strictly_increasing = all(n > 0 for n in deltas)
    strictly_decreasing = all(n < 0 for n in deltas)
    change_within_limit = all(within_limit(n) for n in deltas)

    if (strictly_increasing or strictly_decreasing) and change_within_limit:
        return True
    return False


def validate_v2(sequence):
    """
    do an item wise scan of items
    failure modes:
    - both increasing and decreasing deltas are seen
    - excessive change

    in case of failure, remove that one item and run original validate on that sequence
     - if it succeeds then we're good
     - if it fails then fail the whole sequence
    """
    positives = 0
    negatives = 0
    failures = 0

    for i, (curr_value, next_value) in enumerate(zip(sequence, sequence[1:])):
        delta = next_value - curr_value
        if not within_limit(delta):
            failures += 1
        elif delta > 0:
            positives += 1
        elif delta < 0:
            negatives += 1

        if positives and negatives:
            failures += 1

        # my enumeration index will always be one less than my full sequence length
        # I will have either the first element removal missing or the last one from just looping
        # this is dependent on whether I assign i to the current value or the next value
        # I will need to do 1 more check outside the loop

        if failures:
            return validate(sequence[:i] + sequence[i + 1:]) or validate(sequence[:i + 1] + sequence[i + 2:])
    return True


validate_v2([74, 73, 74, 75, 78])
solve_p1("day_2_example")
solve_p1("day_2")
solve_p2("day_2_example")
solve_p2("day_2")
solve_p2_brute_force("day_2_example")
solve_p2_brute_force("day_2")
