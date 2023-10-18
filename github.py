import PySimpleGUI as sg
from pyodide.http import pyfetch

layout = [
    [sg.Text('PySimpleGUI Web Launcher')],
    [sg.Text('Enter the Owner/Repo/Path of a PySimpleGUI application:')],
    [sg.Text('GitHub Owner/Repo/path:'), sg.Input(k='-URL-', size=(30, 1))],
    [sg.Text('Choose a file:'), sg.Listbox(['loading...', 'Please wait'])],
    [sg.Push(), sg.Button('Go'), sg.Button('Exit')],
]

window = sg.Window('PySimpleGUI Web Launcher', layout)

def load(url):
        res = pyfetch(url)
        print(res)

while True:
    event, values = window.read(timeout=3000)
    # print(event, values)

    if event == '__timeout__':
        print('Timeout!')

    if event == 'Go':
        print("It's go time!", values['-URL-'])
        # load(values['-URL-'])

    if event == 'Exit':
        break

window.close()