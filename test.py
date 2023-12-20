# newWay
import PySimpleGUI as sg

print(__file__)

layout = [
    [sg.T('Hello, World!')],
    [sg.Push(), sg.Ok()],
]

window = sg.Window('Test Window', layout)

while True:
    event, values = await window.readAsync()
    print(event, values)
    if event in (sg.WIN_CLOSED, 'Ok'): break

window.close()