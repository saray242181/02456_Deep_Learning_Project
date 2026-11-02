import math


#Task 2.1
def ode(t):
    m = 1
    mu = 5
    k = 500
    delta = mu/2*m
    omega_zero = math.sqrt(k)
    omega = math.sqrt(omega_zero ** 2 - delta ** 2)
    phi = math.atan(-delta/omega)
    big_a = 1/2*math.cos(phi)
    return math.exp(-delta*t)*(2*big_a*math.cos(phi + omega*t))


if __name__ == '__main__':

    for x in range(10):
        t = 0.05*x
        print(round(ode(t),3))