#Put in torque and RPM
#Calculate power, may not use
#RPM to radians per second
#find rotational freq
#output skin depth, potentially round down
#skin depth determines thickness of plate
#find mag field, to find B
#input air gap
#factor in safety 20 ~ 50% more, goes into B
#sigma in skin depth - conductivity, mostly use aluminum
#use mag field values
#input magnetic force, and surface area, look for if it is greater

#voltage * current

#voltage = 24 per mag
#wattage is 5.5 W per mag
#230 mAmps per mag
import scipy.constants as constants
import math
torque = input("Input torque: ")
RPM = input("Input RPM: ")
polePairs = input("Input # of pole pairs: ")
torque = float(torque)
RPM = float(RPM)
polePairs = float(polePairs)
radsPerSecond = RPM * (2 * constants.pi) / 60
#Heat dissipation as power
#power = torque * radsPerSecond
rotFreq = RPM/60
electromagFreq = rotFreq * polePairs
electromagAngVel = 2 * constants.pi * electromagFreq
conductivityOfAluminum = 3.5 * (10**7)
skinDepth = math.sqrt(2/(constants.mu_0 * conductivityOfAluminum * electromagAngVel))
skinDepthinMM = skinDepth * 1000
print("Skin Depth: ", skinDepth)

skinDepthClosestNumber = math.floor(skinDepthinMM)
print("Closest lower number: ", skinDepthClosestNumber)

innerRadiusofDisc = input("Please input  inner radius of the aluminum disc: ")
innerRadiusofDisc = float(innerRadiusofDisc)
outerRadiusofDisc = input("Please input outer radius of the disc: ")
outerRadiusofDisc = float(outerRadiusofDisc)
magField = math.sqrt((2 * torque)/((constants.pi * conductivityOfAluminum * electromagAngVel * (skinDepthClosestNumber * 0.001)) * ((outerRadiusofDisc**4) - (innerRadiusofDisc**4))))
print("Required Mag Field per magnet: ", magField)
magForce = input("Please input manufacturers magnetic force: ")
magForce = float(magForce)
areaofMag = input("Please input surface area of the magnet: ")
areaofMag = float(areaofMag)
magForce = magForce * 4.44822
magField_2 = math.sqrt((2*constants.mu_0*magForce)/areaofMag)
print("This is the magnetic field of the manufactured magnet: ", magField_2)




