LinkedList = []
for x in range(6):
    LinkedList.append([-1, x + 1])
LinkedList[5][1] = -1
FirstNode = -1
FirstEmpty = 0

def IsEmpty():
    return FirstNode == -1

def IsFull():
    return FirstEmpty == -1

def Traverse():
    Result = []
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        Result.append(LinkedList[CurrentPointer][0])
        CurrentPointer = LinkedList[CurrentPointer][1]
    return Result

def OutputLinkedList():
    global LinkedList, FirstNode
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        print(LinkedList[CurrentPointer][0], end=" ")
        CurrentPointer = LinkedList[CurrentPointer][1]
    print()

def Search(Data):
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        if LinkedList[CurrentPointer][0] == Data:
            return CurrentPointer
        CurrentPointer = LinkedList[CurrentPointer][1]
    return -1

def CountNodes():
    Count = 0
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        Count = Count + 1
        CurrentPointer = LinkedList[CurrentPointer][1]
    return Count

def InsertFront(Data):
    global FirstNode, FirstEmpty
    if FirstEmpty == -1:
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]      
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = FirstNode
    FirstNode = NewNode
    return True

def InsertEnd(Data):
    global FirstNode, FirstEmpty
    if FirstEmpty == -1:
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = -1              
    if FirstNode == -1:                     
        FirstNode = NewNode
    else:
        CurrentPointer = FirstNode
        while LinkedList[CurrentPointer][1] != -1:  
            CurrentPointer = LinkedList[CurrentPointer][1]
        LinkedList[CurrentPointer][1] = NewNode
    return True
