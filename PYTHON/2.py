
a = 55
print(a, type(a), id(a))

a = "danishk"
print(a, type(a), id(a))

a=55.55
print(a, type(a), id(a))

a=False
print(a, type(a), id(a))

a = 44e33
print(a, type(a), id(a))

a = 4+3j
print(a, type(a), id(a))


a = [10, 20, 30, 40, 50, 60, 70]
print(a, type(a), id(a))
print(a[0], a[-1])

a = (10, 20, 30, 40, 50, 60, 70)
print(a, type(a), id(a))
print(a[0], a[-1])
# a[0]=5
# print(a, type(a), id(a))


a = {10, 20, 30, 40, 50, 60, 70}
a = list(a)
print(a, type(a), id(a))
print(a[0], a[-1])


a = "SUAR"
print(a[1])

a = {"STRING":"danishk", "BOOL":True, "FLOAT":55.9, "NIL":None, "INT":35, "LIST":[1, 2, 3], "COMPLEX":45+4j,
    "SET":{9,}, "TUPLE":(10, 20, 30), "DICT":{"DICT":"FINE"}}

print(a["STRING"], a["LIST"], a["DICT"]["DICT"])

print("(LIST+SET)-TUPLE - element game = ans will -8 : RES=>", ((a["LIST"][-1] + list(a["SET"])[0])-a["TUPLE"][1]))

