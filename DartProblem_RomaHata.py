#import random to take random point in the square
import random
#import matplotlib to create graph
import matplotlib.pyplot as plt
#import theoritical pi and log for calculation
from math import pi, log

#a: number of dot for vertical label
a = int(input("Enter the number of simulation times (dot) adding for the vertical label: "))
#l: list of whole simulation times
l = list()

#append dot to the list
for a in range(a):
    #n: number of simulation time
    n = int(input(f"Enter the simulation times {a+1}(st/nd/th): "))
    l.append(n)
    
#t: number of coordinates hit inside the unit circle
t=0
#s: simulation time in the loop
s=1
#xsim: list of smilation times for x axis
xsim = list()
#yerror: list of errors for y axis
yerror = list()

#execute each simulation time in the label list l
for sim in l:
    
    #execute simulation
    while s <= sim:
        
        #x coordinate
        x = random.random()
        #y coordinate
        y = random.random()
        
        #chech if the coordinate hit inside the unit circle
        if (x**2+y**2)**(1/2) < 1:
            t+=1
        s+=1
    
    
    #calculate experimental pi since t/sim = pi/4
    piex = t/sim*4
    
    #calculate error using (my pi estimate - actual value of pi)/actual value of pi
    error = abs((piex-pi)/pi*100)
    
    #list error in the axis list
    yerror.append(error)

#since x simulation time is exact same with l list
xsim = l

#set the list to label for graph
logxaxis = list()
logyaxis = list()

#take a log for each elemnts in the list xsim and yerror for each axis
for ele in xsim:
    logxaxis.append(log(ele,10))
for ele in yerror: 
    logyaxis.append(log(ele,10))

#set the graph
plt.plot(logxaxis, logyaxis, marker = "o", color = "black", linestyle = "-")
plt.title("log10(number of darts thrown) vs log10(error)")
plt.xlabel("log10(Number of darts thrown)")
plt.ylabel("log10(error)")

#print the graph
plt.show()

##result (simulation time, pi, error, log(simulation time), log(error))
#(    1,      0,      100, 0,        2)
#(   10,    2.8, 10.87323, 1,  1.03636)
#(  100,   3.04,  3.23379, 2,  0.50971)
#( 1000,  3.124,  0.55999, 3, -0.25182)
#(10000, 3.1434,  0.05752, 4, -1.24018)

##prediction
#I can predict that if simulation time approach to infinite error approach to 0

##How slow my calculation (wing 101 with Roma Mac Book Air)
#1 to 10^6 cannot be recorded
#10^7 times 2.06, 1.93, 2.03 (s)
#10^8 times 18.07, 18.22, 18.23 (s)
#10^9 times 178.08 (s)
