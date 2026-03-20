def ParseSat(filename: str) -> (int, int, list):
    cnt_vars = 0
    cnt_brackets = 0
    brackets = []
    with open(filename, 'r') as file:
        lines = file.readlines()
        cnt_vars, cnt_brackets = map(int, lines[0].split())
        for line in lines[1:]:
            brackets.append(list(map(int, line.split())))
    return cnt_vars, cnt_brackets, brackets
