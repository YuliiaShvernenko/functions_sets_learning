def common_elements():
    first_lst = []
    second_lst = []
    for el in range(0,100):
        if el % 3 == 0:
            first_lst.append(el)
        if el % 5 == 0:
            second_lst.append(el)
    return set(first_lst).intersection(set(second_lst))

