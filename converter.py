hex_map = {"A": 10, "B": 11, "C": 12, "D": 13, "E": 14, "F": 15}


def from_decimal(to_sys, number):
    int_num = int(number)
    arr = []
    while int_num >= 1:
        insert_num = int_num % to_sys
        if insert_num > 9:
            arr.append(next((key for key, val in hex_map.items() if val == insert_num)))
        else:
            arr.append(str(insert_num))
        int_num = int(int_num / to_sys)
    arr.reverse()
    final_str = ""
    return final_str.join(arr)


def to_decimal(from_sys, number):
    reversed_number = number[::-1]
    acc = 0
    power_index = 0
    for i in reversed_number:
        if set(i).issubset(set(hex_map.keys())):
            int_i = hex_map[i]
            acc += int_i * (from_sys**power_index)
            power_index += 1
        else:
            int_i = int(i)
            acc += int_i * (from_sys**power_index)
            power_index += 1
    return str(acc)


def convert(start_system, end_system, number):
    if start_system == 10:
        return from_decimal(end_system, number)
    else:
        decimal = to_decimal(start_system, number)
        if end_system == 10:
            return str(decimal)
        else:
            return from_decimal(end_system, decimal)
