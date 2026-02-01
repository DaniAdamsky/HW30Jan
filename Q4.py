AscendingNumbers = 1
PrevNum = None
while AscendingNumbers < 3:
    Num = int(input("Enter a number: "))
    if PrevNum is None:
        PrevNum = Num
    if Num > PrevNum:
        AscendingNumbers += 1
    else:
        AscendingNumbers = 1
    PrevNum = Num
print("the previous 3 numbers were ascending")

