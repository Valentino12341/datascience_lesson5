import matplotlib.pyplot as plt
import numpy as np

print("Hello World")

x = [1,2,3,4,5,6]
y = [1,2,3,4,5,6]

plt.plot(x,y)
plt.show()

plt.plot(x,y,"ro")

plt.show()

plt.plot(x,y,"g^")

plt.show()

plt.plot(x,y,"r--")

plt.show()

plt.plot(x,y,"b--")

plt.show()

plt.plot(x,y,"b-")

plt.show()

plt.plot(x,y,"b^")

plt.show()


plt.plot(x,y,"r-")
plt.axis([0,10,0,200])  #  the [0,10 ] is for the X axis and  0,200 for the Y 
plt.show()

plt.plot(x,y,"r--",label="y=x",linewidth = 4)
plt.axis([0,10,0,50])
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Sample Graph")

plt.legend()
plt.show()



x = np.arange(0,10.2 , 0.2)
print(x)

y1 = x**2
y2 = x**3

plt.plot(x,y1, "go",x,y2,"b^")

plt.show()


# linear equation


x = np.linspace(-5,5,100)       # linspace  the (-5,5) is  in between this its gonna create a 100 random numbers 
#print(x)
m = 2
c = 1
y = (m*x)+c
plt.plot(x,y,label=f'y ={m}x +{c}')
plt.xlabel("X-axis")
plt.ylabel("y-axis")
plt.title("linear equation")
plt.legend()
plt.show()



# bar graph
x= [1,3,5,7,6,16]
y= [2,4,6,8,5,1]
plt.bar(x,y,color = "b")
plt.show()

plt.bar([1,3,5,7],[2,6,4,9],color = "b")

plt.bar([1,4,6,8],[4,2,6,3],color = "r") # the first  [ is for x axis ]  the second [ is of y axis ] if it gous over eachother it just shows the last one oyu placed 
plt.show()



plt.bar(["male literacy", "female literacy","dog literacy"] , [90, 94,1 ] )
plt.show()

plt.bar(["male passangers", "female passangers","crew members"],[51,54,8])
plt.show()

plt.bar(["class-1 ","class-2","class-3"],[10,24,47])
plt.show()