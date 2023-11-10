# print('hello, world')

# import matplotlib
# print(matplotlib.figure)
# import numpy as np

# # mpl.use("module://matplotlib.backends.html5_canvas_backend")

# fig = matplotlib.figure.Figure(figsize=(5, 4), dpi=100)
# t = np.arange(0, 3, .01)
# fig.add_subplot(111).plot(t, 2 * np.sin(2 * np.pi * t))

# fig.show()


import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import PySimpleGUI as sg
import random

layout=[[sg.B('Draw'),sg.B('Delete')],[sg.Canvas(key='canvas1')]]

window=sg.Window("Test", layout)

def draw_figure(canvas, figure):
    figure_canvas_agg = FigureCanvasTkAgg(figure, canvas)
    figure_canvas_agg.get_tk_widget().forget()
    figure_canvas_agg.draw()
    figure_canvas_agg.get_tk_widget().pack(side='top', fill='both', expand=1)
    return figure_canvas_agg

def drawBars(x_data,y_data,barColor,legend):
    plt.cla()
    p1 = plt.bar(x_data, y_data, width=0.9, color=barColor)
    plt.legend((p1[0],), (legend,))
    plt.tight_layout()
    fig = plt.gcf()
    return fig

l=range(1,10)
y_data=list(l)
x_data=list(random.sample(l,len(l)))

figure_canvas_agg = None

while True:
    event, value = window.read()
    if event == sg.WIN_CLOSED:
        break
    if event == 'Draw':
        if figure_canvas_agg is not None:
            figure_canvas_agg.clear()
        figure_canvas_agg = draw_figure(window['canvas1'].TKCanvas, drawBars(x_data,y_data,'red','plot'))
    if event == 'Delete':
        if figure_canvas_agg is not None:
            figure_canvas_agg.clear()
window.close()