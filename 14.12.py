# svars = [2, 5, 3, 6, 4]

# for i in range(1, len(svars), -1):
#     kaste = svars[i]
#     kaimins1 = svars[i+1]
#     kaimins2 = svars[i-1]

#     if kaste > kaimins1 and kaste > kaimins2:
#         print(kaste)

# skaits = len(kaste)
# print(skaits)

# def uzd_1():
#     n = int(input())
#     a = list(map(int, input().split()))
#     count = 0

#     for i in range(1, n - 1):
#         if a[i] > a[i - 1] and a[i] > a[i + 1]:
#             count += 1
#     print(count)

# def uzd_2():
#     password = input()
#     unikalie = set(password)

#     if len(unikalie) == len(password):
#         print("Droša")
#     else:
#         print("Nedroša")

# def uzd_3():
#     teksts = input().lower()
#     punktuacija = ".,!?;:()-\"'"

#     for simbols in punktuacija:
#         teksts = teksts.replace(simbols, " ")

#     vardi = teksts.split()
#     counts = {}

#     for vards in vardi:
#         if vards in counts:
#             counts[vards] += 1
#         else:
#             counts[vards] = 1

#     max_count = 0
#     max_word = "Nav"

#     for vards in counts:
#         if counts[vards] > max_count:
#             max_count = counts[vards]
#             max_word = vards
    
#     print(vards)

# def uzd_4():
#     teksts = input()
#     stack = []

#     for simbols in teksts:
#         if simbols in "([{":
#             stack.append(simbols)

#         elif simbols in ")]}":
#             if len(stack) == 0:
#                 print("Nepareizi")
#                 return

#             last = stack[-1]

#             if last == "(" and simbols == ")":
#                 stack.pop()
#             elif last == "[" and simbols == "]":
#                 stack.pop()
#             elif last == "{" and simbols == "}":
#                 stack.pop()
#             else:
#                 print("Nepareizi")
#                 return

#     if len(stack) == 0:
#         print("Pareizi")
#     else:
#         print("Nepareizi")

def uzd_5():
    







#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# uzd_1()
# uzd_2()
# uzd_3()
# uzd_4()
uzd_5()