# Lab 03 Exercise 5: Race Overtake Detector
def find_position(checkpoint, car):
    for i in range(len(checkpoint)):
        if checkpoint[i] == car:
            return i

def did_overtake(cp1, cp2, car1, car2):
    return find_position(cp1, car1) > find_position(cp1, car2) and find_position(cp2, car1) < find_position(cp2, car2)
