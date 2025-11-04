import math
import matplotlib.pyplot as plt
x_data=[1,2,3,4,5,6,7,8]
y_data=[0,0,0,0,1,1,1,1]
def sigmoid(x):
    return 1/(1+math.exp(-x))
def predict(x):
    return sigmoid(1.5*x-6)
plt.scatter(x_data,y_data,color="red",label="Data points")
curve_x=[i/10 for i in range(0,100)]
curve_y=[predict(i) for i in curve_x]
plt.plot(curve_x,curve_y,color="blue",label="Logistic curve")
plt.title("Data point")
plt.xlabel("Study hours")
plt.ylabel("Pass(1)/Fail(0)")
plt.legend()
plt.show()