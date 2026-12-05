
def main():
    numbers: list[str] = []

    with open("day_1/input.txt") as input_file:
        for line in input_file.readlines():
            numbers.append(line.strip("\n"))

    counters: dict[str, int] = {}
    for number in numbers:
        if number in counters.keys():
            counters[number] += 1
        else:
            counters[number] = 1

    most_common = sorted(counters.items(), key=lambda x: x[1], reverse=True)
    least_common = sorted(counters.items(), key=lambda x: x[1], reverse=False)
    a, b, c = most_common[:3]
    x, y, z = least_common[:3]
    print(int(a[0]) * int(b[0]) * int(c[0]))  # 273992372
    print(int(x[0]) * int(y[0]) * int(z[0]))  # 100606968

if __name__ == '__main__':
    main()
