import PySimpleGUI as sg
import pyfiglet

text = ' PySimpleGUI'
width = 110
fonts = 'big_money-nw big_money-ne big_money-se big_money-sw'.split(' ')

figlets = [pyfiglet.Figlet(font=font, width=width).renderText(text) for font in fonts]

layout = [
    [sg.Multiline(size=(width, 10), font=('Courier', 4), key='-OUTPUT-')],
    [sg.Push(), sg.Cancel()],
]

window = sg.Window('PySimpleGUI', layout)

index = 0

while True:
    event, values = window.read(timeout=150)
    if event in ('Cancel', sg.WIN_CLOSED): break
    if event == '__TIMEOUT__':
        window['-OUTPUT-'].update(figlets[index].rstrip())
        index = (index + 1) % len(fonts)

window.close()
