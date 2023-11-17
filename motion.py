import PySimpleGUI as sg

sg.theme("DarkAmber")

layout = [[sg.Text("Mouse Coord:"), sg.Text(size=20, key='Coordinate')]]
window = sg.Window("Mouse Coord", layout, finalize=True)
window.bind('<Motion>', 'Motion')

while True:

    event, values = window.read()

    if event == sg.WIN_CLOSED:
        break
    elif event == 'Motion':
        e = window.user_bind_event
        window['Coordinate'].update(f'({e.x}, {e.y})')

window.close()