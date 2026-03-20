
def CheckSat(cnt_brackets: int, brackets: list, values: list) -> bool:
    for i in range(cnt_brackets):
        is_completed = False
        for bracket in brackets:
            for var in bracket:
                # var -> need value = 1
                # ¬var -> need value = 0
                if values[abs(var) - 1] == 1:
                    if var > 0:
                        is_completed = True
                        break
                elif var < 0:
                    is_completed = True
                    break
            if not is_completed:
                return False
    return True
