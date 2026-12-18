from dataclasses import dataclass
import math
from enum import Enum
import numpy as np

R = 6371 # radius of the earth(km)

@dataclass
class countries: 
    Id: str 
    lat: float
    long: float
    name: str

@dataclass
class InCountry:
    Id: str
    pos: int
    CartCoord: list[float]
    DistToTarget: float
    DistToTargetChord: float




def getarray(file):
    arrayOfRecords =[]
    with open(file, "r") as f:
        for line in f:
            row = line.strip().split(",")
            arrayOfRecords.append({'Id': row[0], 'lat': math.radians(float(row[1])), 'long': math.radians(float(row[2])), 'name': row[3],}) #turns deg lat/long to rad
    f.close()
    return(arrayOfRecords)


def To3DCartInates(arrayOfRecords, countryPOS, countryPOS1, countryPOS2): #Convert Lat/Long to 3D Cartesian Coordinates
    pos0 = [R*math.cos(arrayOfRecords[countryPOS]['lat'])*math.cos(arrayOfRecords[countryPOS]['long']),
            R*math.cos(arrayOfRecords[countryPOS]['lat'])*math.sin(arrayOfRecords[countryPOS]['long']),
            R*math.sin(arrayOfRecords[countryPOS]['lat'])]

    pos1 = [R*math.cos(arrayOfRecords[countryPOS1]['lat'])*math.cos(arrayOfRecords[countryPOS1]['long']),
            R*math.cos(arrayOfRecords[countryPOS1]['lat'])*math.sin(arrayOfRecords[countryPOS1]['long']),
            R*math.sin(arrayOfRecords[countryPOS1]['lat'])]

    pos2 = [R*math.cos(arrayOfRecords[countryPOS2]['lat'])*math.cos(arrayOfRecords[countryPOS2]['long']),
            R*math.cos(arrayOfRecords[countryPOS2]['lat'])*math.sin(arrayOfRecords[countryPOS2]['long']),
            R*math.sin(arrayOfRecords[countryPOS2]['lat'])]

    return(pos0,pos1,pos2)



def DistsToChord(dist, dist1, dist2): #Convert Surface Distances to Straight-Line (Chord) Distances
    D = 2*R*math.sin(dist/(2*R))
    D1 = 2*R*math.sin(dist1/(2*R))
    D2 = 2*R*math.sin(dist2/(2*R))

    return(D, D1, D2)

#def FindIntersect()

def findPosWithID(ID, arrayOfRecords):     #WORKING :)
    result = 0
    for i in range(len(arrayOfRecords)):
        if ID == arrayOfRecords[i]['Id']:
            result = i
            break
    return(result)
    

def getInput():     #WORKING :)
    id0 = input("input the 1st 2 letter country id:\t").upper
    id1 = input("input the 2nd 2 letter country id:\t").upper
    id2 = input("input the 3rd 2 letter country id:\t").upper

    dist0 = input("input the 1st distance:\t")
    dist1 = input("input the 2nd distance:\t")
    dist2 = input("input the 3rd distance:\t")

    country0 = InCountry(id0, findPosWithID(id0, countries), [0,0,0], dist0, 0)
    country1 = InCountry(id1, findPosWithID(id1, countries), [0,0,0], dist1, 0)
    country2 = InCountry(id2, findPosWithID(id2, countries), [0,0,0], dist2, 0)

    return(country0, country1, country2)




# MAIN LOGIC


countries = getarray('countries.csv')

input0, input1, input2 = getInput()

input0['CartCoord'], input0['CartCoord'], input0['CartCoord'], = To3DCartInates(countries, input0['pos'], input1['pos'], input2['pos']) # CartCoord = 3D Cartesian Coordinate

print(input0['CartCoord'], input0['CartCoord'], input0['CartCoord'])

#turn great circle distances to chord distances
