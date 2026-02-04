from enum import Enum,auto

class expression(Enum):
    constant = auto()
    function = auto()
    application = auto()

def evaluate(tup):
    e_type, data = tup
    match(e_type):
        case(expression.constant):
            pass
        case(expression.function):
            if data[0] == 'S':
                print(f"{data} == {data[1]}{data[3]}{data[1]}{data[2]}")
            
        case(expression.application):
            pass
if __name__ == '__main__':
    sample = 'SIII'
    tup = (expression.function,sample)
    evaluate(tup)

