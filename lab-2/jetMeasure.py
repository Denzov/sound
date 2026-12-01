# jetMeasure.py

import sys
import time
import numpy as np
import jetFunctions as j

j.initSpiAdc()
j.initStepMotorGpio()

count = 60           # точек в профиле
stepsBetween = 28    # шагов между точками: 28 шагов = 1 мм
samples = 10         # отсчётов в одной точке, с паузой 0.05 с

data_path = "data/"
filename = sys.argv[1] 

rows = []

try:
    values = []
    for i in range(count):
        for k in range(samples):
            values.append(j.getAdc())
            time.sleep(0.05)
        rows.append((i * stepsBetween, np.median(values)))

        j.stepForward(stepsBetween)
        time.sleep(0.2)

    np.savetxt(data_path + filename, np.array(rows), fmt=["%d", "%.1f"], header="step adc")

    # настроить двигатель и АЦП
    # для каждой из count точек:
    #     прочитать samples отсчётов, добавить в список среднее и номер шага
    #     сдвинуть трубку на stepsBetween шагов вперёд и подождать 0.2 с
    # вернуть трубку на count * stepsBetween шагов назад
    # сохранить список в файл с говорящим именем
finally:
    j.deinitSpiAdc()
    j.deinitStepMotorGpio()
    # освободить АЦП и выводы двигателя