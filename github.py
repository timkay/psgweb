import PySimpleGUI as sg
from js import location

layout = [
    [sg.Text('PySimpleGUI Web Launcher')],
    [sg.Text('Enter the URL of a PySimpleGUI application:')],
    [sg.Text('(The URL should take you to the raw code.)')],
    [sg.Input(k='-URL-', enable_events=True, size=(45, 1))],
    [sg.Text('Choose a file:'), sg.Listbox(['loading...', 'Please wait'])],
    [sg.Push(), sg.Button('Go'), sg.Button('Exit')],
]

window = sg.Window('PySimpleGUI Web Launcher', layout)

# window['-URL-'] = 'https://raw.githubusercontent.com/clear-code-projects/PySimpleGuiUltimate/main/calculator.py'
# window['-URL-'] = 'https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Invisible_Elements_Pinning.py'

while True:



    event, values = window.read()
    print(event, values)

    if event == 'Go' or event == '-URL-':
        url = values['-URL-']
        if url:
            print('-->', url)
            if url.startswith('https://'):
                print(location)
                parts = location.href.split('/')
                print(parts)
                prefix = '/'.join(parts[0:5])
                url = prefix + '/' + url.replace('https://', '').replace('.', '%252E')
            print(url)
            location.href = url

    if event == 'Exit':
        break

window.close()