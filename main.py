
import PySimpleGUI as sg

# All the stuff inside your window.
layout = [  [sg.Text('Some text on Row 1')],
            [sg.Text('Enter something on Row 2'), sg.InputText()],
            [sg.Button('Ok'), sg.Button('Cancel')] ]

# Create the Window
window = sg.Window('Hello Example', layout)
    
def EVENT_LOOP():

    # Event Loop to process "events" and get the "values" of the inputs
    while True:
        event, values = window.read()
        print(f'event={event} values={values}')
    
        # if user closes window or clicks cancel
        if event == sg.WIN_CLOSED or event == 'Cancel':
            break
    
        print('You entered ', values[0])
        return
    
    window.close()

sg.EVENT_LOOP(EVENT_LOOP)

# print('Hello from main.py!')
# a = 3 + 70
# print(f'{a=}')

# import js

# proxy = js.eval("""
#     ({
#         a: 7,
#         b: 9,
#         $c: 11,
#     })
# """)
# obj = proxy.to_py()
# print(f'{obj=}')


# print('before')
# read()
# print('after')
