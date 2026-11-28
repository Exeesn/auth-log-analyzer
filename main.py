records = [
    "09:00 / alice / 192.0.2.10 / FAIL",
    " 09:01/bob / 192.0.2.20 / FAIL ",
    "09:02 / alice/192.0.2.10 / FAIL",
    "09:03 / bob / 192.0.2.20 / OK",
    "09:04 / alice / 192.0.2.10 / FAIL",
    "09:05 / alice / 192.0.2.10 / FAIL",
    "09:06 / broken record",
    "09:07 / alice / 192.0.2.30 / OK",
    "09:08 / alice / 192.0.2.30 / FAIL",
    "09:09 / bob / 192.0.2.20 / FAIL",
    "09:10 / bob / 192.0.2.20 / OK",
]

count_fail_1 = 0
count_fail_2 = 0
count_acc = 0
count_inc = 0

for a in records:
    b = a.split("/")
    count_split = len(b)
    if count_split != 4:
        count_inc += 1 
        print("Ошибка чтения")
        continue
    one_split = b[0].strip()
    two_split = b[1].strip()
    three_split = b[2].strip()
    four_split = b[3].strip()

    if one_split == "":
        count_inc += 1
        print("Ошибка чтения")
        continue
    if two_split == "":
        count_inc += 1
        print("Ошибка чтения")
        continue
    if three_split == "":
        count_inc += 1
        print("Ошибка чтения")
        continue
    if four_split == "":
        count_inc += 1
        print("Ошибка чтения")
        continue

    if four_split == "OK" or four_split == "FAIL":
        count_acc += 1

        if two_split == "alice":
            if four_split == "FAIL":
                count_fail_1 += 1
                if count_fail_1 == 3:
                    print(f"WARN {two_split}")
            else:
                if count_fail_1 >= 3:
                    print(f"HIGH!!! {two_split}: {count_fail_1} ошибок. IP этого входа: {three_split}")
                count_fail_1 = 0
        elif two_split == "bob":
            if four_split == "FAIL":
                count_fail_2 += 1
                if count_fail_2 == 3:
                    print(f"WARN {two_split}")
            else:
                if count_fail_2 >= 3:
                    print(f"HIGH!!! {two_split}: {count_fail_2} ошибок. IP этого входа: {three_split}")
                count_fail_2 = 0
    else: 
        count_inc += 1
        print("Ошибка чтения")



print(f"Количество обработанных записей: {count_acc}")
print(f"Количество пропущенных записей: {count_inc}")
        
    





