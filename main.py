from tkinter import *
from random import randint

import matplotlib.pyplot as plt
import numpy as np
import math
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg, NavigationToolbar2Tk)
from matplotlib.figure import Figure


# Формула позиционирования окна по центру экрана
def center_position(win, w, h):
    win.geometry(f"{w}x{h}+{(win.winfo_screenwidth() - w) // 2}+{(win.winfo_screenheight() - h) // 2}")


# Функция подбрасывания монеты
def flip_coin():
    return randint(0, 1)


# Функция проведения эксперимента по подбрасывания монеты N раз с подсчетом частот.
def experiment(N):
    result = np.zeros(N)
    counter = 0
    for i in range(N):
        fc = flip_coin()
        if fc == 1:
            counter += 1
        result[i] = counter / (i + 1)
    return result


# Функция моделирования M серий экспериментов по подбрасыванию N раз монеты.
def exp_serial(M, N):
    result = np.zeros((M, N))
    for i in range(M):
        result[i,] = experiment(N)
    return result


# Функция вычисления средней частоты по столбцам
def mean(vs):
    return np.mean(vs, axis=0)


# Функция вычисления доверительного интервала
def conf_interval(vs, alpha):
    m = vs.shape[0]  # Берем столбец матрицы
    a = (1 - alpha) / 2
    m_down = int(m * a)  # Вычисляем коэффициент (одно значение в столбце матрицы) нижнего интервала
    m_up = m - m_down - 1  # Вычисляем коэффициент (одно значение в столбце матрицы) верхнего интервала

    sorted_vs = np.sort(vs, axis=0) # Сортируем матрицу

    # На каждом столбце матрицы получаем значения доверительного интервала вставляя коэффициенты в индекс
    return np.apply_along_axis(lambda x: np.array([x[m_down], x[m_up]]), 0, sorted_vs)


# Функция приближенного вычисления квантиля стандартного нормального распределения
def normal_quantile(p):
    return 4.91 * (p ** 0.14 - (1 - p) ** 0.14)


def clearAll():
    for item in canvas.get_tk_widget().find_all():
        canvas.get_tk_widget().delete(item)


# Рисуем графики
def drawGraphics():
    # Инициализируем графики
    fig = Figure(figsize=(8, 5))
    ax1 = fig.add_subplot(2, 1, 1)  # График серий и экспериментов подбрасываний монетки
    ax2 = fig.add_subplot(2, 1, 2)  # График ошибки

    # График в окне приложения
    canvas = FigureCanvasTkAgg(fig, master=root)

    m = M.get()
    n = N.get()
    vs = exp_serial(m, n)
    alpha = ALPHA.get()

    # Рисуем графики по условию
    if checkMean.get() and checkConf.get():  # draw mean and conf
        confidence_interval = conf_interval(vs, alpha)

        mean_values = mean(vs)

        ax1.set_xscale('log')

        for i in range(m):
            ax1.plot(range(1, n + 1), vs[i], color='black')

        ax1.plot(range(1, n + 1), confidence_interval[0,], color="yellow")
        ax1.plot(range(1, n + 1), confidence_interval[1,], color="yellow")

        ax1.plot(range(1, n + 1), mean_values, color="red")

        coef = normal_quantile((1 + alpha) / 2)

        # Зависимость экспериментальной ошибки от количества подбрасывания монеты
        exp_error = (confidence_interval[1,] - confidence_interval[0,]) / 2

        # Теоретическая ошибка частоты от количества подбрасывания монеты
        theory_error = np.zeros(n)
        for i in range(1, n + 1):
            theory_error[i - 1] = coef * math.sqrt(0.5 * 0.5 / i)

        ax2.set_xscale('log')

        ax2.plot(range(1, n + 1), theory_error, color="blue")
        ax2.plot(range(1, n + 1), exp_error, "r--")
    elif not checkMean.get() and checkConf.get():  # draw conf
        confidence_interval = conf_interval(vs, alpha)

        mean_values = mean(vs)

        ax1.set_xscale('log')

        for i in range(m):
            ax1.plot(range(1, n + 1), vs[i], color='black')

        ax1.plot(range(1, n + 1), confidence_interval[0,], color="yellow")
        ax1.plot(range(1, n + 1), confidence_interval[1,], color="yellow")

        coef = normal_quantile((1 + alpha) / 2)

        # Зависимость экспериментальной ошибки от количества подбрасывания монеты
        exp_error = (confidence_interval[1,] - confidence_interval[0,]) / 2

        # Теоретическая ошибка частоты от количества подбрасывания монеты
        theory_error = np.zeros(n)
        for i in range(1, n + 1):
            theory_error[i - 1] = coef * math.sqrt(0.5 * 0.5 / i)

        ax2.set_xscale('log')

        ax2.plot(range(1, n + 1), theory_error, color="blue")
        ax2.plot(range(1, n + 1), exp_error, "r--")
    elif checkMean.get() and not checkConf.get():
        confidence_interval = conf_interval(vs, alpha)

        mean_values = mean(vs)

        ax1.set_xscale('log')

        for i in range(m):
            ax1.plot(range(1, n + 1), vs[i], color='black')

        ax1.plot(range(1, n + 1), mean_values, color="red")

        coef = normal_quantile((1 + alpha) / 2)

        # Зависимость экспериментальной ошибки от количества подбрасывания монеты
        exp_error = (confidence_interval[1,] - confidence_interval[0,]) / 2

        # Теоретическая ошибка частоты от количества подбрасывания монеты
        theory_error = np.zeros(n)
        for i in range(1, n + 1):
            theory_error[i - 1] = coef * math.sqrt(0.5 * 0.5 / i)

        ax2.set_xscale('log')

        ax2.plot(range(1, n + 1), theory_error, color="blue")
        ax2.plot(range(1, n + 1), exp_error, "r--")
    else:
        confidence_interval = conf_interval(vs, alpha)

        mean_values = mean(vs)

        ax1.set_xscale('log')

        for i in range(m):
            ax1.plot(range(1, n + 1), vs[i], color='black')

        coef = normal_quantile((1 + alpha) / 2)

        # Зависимость экспериментальной ошибки от количества подбрасывания монеты
        exp_error = (confidence_interval[1,] - confidence_interval[0,]) / 2

        # Теоретическая ошибка частоты от количества подбрасывания монеты
        theory_error = np.zeros(n)
        for i in range(1, n + 1):
            theory_error[i - 1] = coef * math.sqrt(0.5 * 0.5 / i)

        ax2.set_xscale('log')

        ax2.plot(range(1, n + 1), theory_error, color="blue")
        ax2.plot(range(1, n + 1), exp_error, "r--")

    canvas.get_tk_widget().place(x=0, y=70)  # Размещаем графики в окне

    l5['text'] = f'{mean_values[-1]} ± {(confidence_interval[1, -1] - confidence_interval[0, -1]) / 2}'


# ==================================================================

# Создание и настройка начального окна
root = Tk()

# Название окна
root.title('Подбрасывание монетки')

# Запрещаем изменение размера окна
root.resizable(False, False)

# Определяем размеры экрана и позиционируем по центру
center_position(root, 800, 620)

# МЕТКИ, ВВОД И МЕТАПЕРЕМЕННЫЕ
M = IntVar()
N = IntVar()
ALPHA = DoubleVar()
l1 = Label(text="Число серий экспериментов M = ")
l1.place(x=3, y=20)
entryM = Entry(textvariable=M)
entryM.insert(0, '10')
entryM.place(x=200, y=20)
l2 = Label(text="Число экспериментов N =")
l2.place(x=40, y=40)
entryN = Entry(textvariable=N)
entryN.insert(0, '100')
entryN.place(x=200, y=40)
l3 = Label(text="Доверительный интервал = ")
l3.place(x=330, y=20)
entryAlpha = Entry(textvariable=ALPHA)
entryAlpha.delete(0, END)
entryAlpha.insert(END, '0.9')
entryAlpha.place(x=495, y=20)

# ЧЕКБОКСЫ И ИХ МЕТАПЕРЕМЕННЫЕ
checkMean = BooleanVar()
checkConf = BooleanVar()
c1 = Checkbutton(text="Средняя частота", variable=checkMean)
c1.place(x=330, y=40)
c2 = Checkbutton(text="Доверительный интервал", variable=checkConf)
c2.place(x=450, y=40)

# ГРАФИКИ
# Инициализируем графики
fig = Figure(figsize=(8, 5))
ax1 = fig.add_subplot(2, 1, 1)  # График серий и экспериментов подбрасываний монетки
ax2 = fig.add_subplot(2, 1, 2)  # График ошибки

# График в окне приложения
canvas = FigureCanvasTkAgg(fig, master=root)

# КНОПКИ
btnCompute = Button(text="Вычислить", command=drawGraphics)
btnCompute.place(x=650, y=40)

l4 = Label(text="Оценка вероятности выпадения орла и ошибки вычисления:")
l4.place(x=20, y=570)

l5 = Label()
l5.place(x=21, y=590)

# Зациклим окно
root.mainloop()
