# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations,name):
    i = 0
    while i < len(stations):
        if stations[i] == name:
            return i
        i = i + 1
    return -1 

def count_stops(station,start_station,end_station):
    start = find_station(station,start_station)
    end = find_station(station,end_station)

    if start == -1 or end == -1:
        return -1
    else:
        stop = end - start
    return stop