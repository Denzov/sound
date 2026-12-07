import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

plt.figure(figsize=(10,6))

names = ['00mm.txt', '10mm.txt', '20mm.txt', '30mm.txt', '40mm.txt', '50mm.txt', '60mm.txt', '70mm.txt', '78mm.txt']

for i in range(len(names)):
    t = i / (len(names) - 1)

    is_next = False
    try:
        data = np.loadtxt('data-new/' + names[i], delimiter=' ')
        
    except:
        is_next = True

    if(is_next):
        continue

    mean = data[0:4, 1].mean()
    color=(1-0.8*t, 0, t)
    plt.plot(data[:,0], data[:,1] - mean, color=color)
plt.show()