def monday():
    return "monday"
def tuesday():
    return "tuesday"
def wednesday():
    return "wednesday"
def thursday():
    return "thursday"
def friday():
    return "friday"
def saturday():
    return "saturday"
def sunday():
    return "sunday"
def default():
    return "Incorrect day"

switcher = {
    1: monday,
    2: tuesday,
    3: wednesday,
    4: thursday,
    5: friday,
    6: saturday,
    7: sunday
    }

def switch(dayOfWeek):
    return switcher.get(dayOfWeek, default)()


dict = {1:{"k":52654 , "m":989 } , 2: {"k":52 , "m":99 }}
#for key , val in dict.items():
#    dict[switcher(key)] = val["k"]

for a in [1,2,3,4,5,6]:
    k = switcher[a]()
    print(k)