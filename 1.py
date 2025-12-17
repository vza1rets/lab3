def count_positions(base, desert):
    N1 = len(base)
    M1 = len(base[0])
    N2 = len(desert)
    M2 = len(desert[0])

    if N1 > N2 or M1 > M2:
        return 0

    count = 0

    for x in range(N2 - N1 + 1):
        for y in range(M2 - M1 + 1):
            valid = True

            for i in range(N1):
                for j in range(M1):
                    if base[i][j] == '#':
                        if desert[x + i][y + j] != '#':
                            valid = False
                            break
                if not valid:
                    break

            if valid:
                count += 1

    return count


def main():
    with open('INPUT.TXT', 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()

    first_line = lines[0].split()

    N1 = int(first_line[0])
    M1 = int(first_line[1])

    base = []
    for i in range(1, N1 + 1):
        if i >= len(lines):
            break
        base.append(lines[i])

    lines = lines[N1 + 1:]

    if not lines:
        return

    map_line = lines[0].split()

    N2 = int(map_line[0])
    M2 = int(map_line[1])

    desert = []
    for i in range(1, N2 + 1):
        if i >= len(lines):
            break
        desert.append(lines[i])

    result = count_positions(base, desert)

    with open('OUTPUT.TXT', 'w', encoding='utf-8') as f:
        f.write(str(result))


if __name__ == '__main__':
    main()