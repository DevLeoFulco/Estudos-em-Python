#primeiro o from indica de qual modulo deseja importar
#depois o import tras qual a função daquele modulo deseja
from datetime import datetime #Aqui esta sendo importado a função datetime do modulo tambem chamado datetime

odds = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19,
        21, 23, 25, 27, 29, 31, 33, 35, 37, 39,
        41, 43, 45, 47, 49, 51, 53, 55, 57, 59]

right_this_minute = datetime.now().today().minute
if right_this_minute in odds:
    print("This minute seems a little odd.")
else:
    print("Not an odd minute.")
