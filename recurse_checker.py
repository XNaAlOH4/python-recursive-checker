def getInner(e, thing):
    if(isinstance(e, str)):
        return e
    if(isinstance(e, dict)):
        for i in e.keys():
            if thing in str(e[i]):
                print(i)
        return
    a = 0
    for i in e:
        if thing in str(i):
            print(a)
        a+=1


def findDeep(e, thing, t):
    global maxt
    if isinstance(e,str) or isinstance(e,int):
        print("E found\n")
        return e
    if e is None:
        print("E None\n")
        return e
    if t == -1:
        print("Limit hit\n")
        return e
    if(isinstance(e, dict)):
        for i in e.keys():
            if thing in str(e[i]):
                print(f'[\'{i}\']', end='')
                findDeep(e[i], thing, t-1)
        return
    a = 0
    for i in e:
        if thing in str(i):
            print(f'[{a}]', end='')
            findDeep(i, thing, t-1)
        a+=1

def printDeepTree(container, tofind, depth=25, max_depth=25):
    if isinstance(container,str) or isinstance(container,int):
        print("Found\n")
        return
    if container is None:
        print("None\n")
        return
    if depth == -1:
        print("Limit hit\n")
        return
    if(isinstance(container, dict)):
        for i in container.keys():
            if tofind in str(container[i]):
                print(f'{' '*(max_depth-depth)}[\'{i}\']')
                printDeepTree(container[i], tofind, depth-1, max_depth)
        return
    a = 0
    for i in container:
        if tofind in str(i):
            print(f'{' '*(max_depth-depth)}[{a}]')
            printDeepTree(i, tofind, depth-1, max_depth)
        a+=1
