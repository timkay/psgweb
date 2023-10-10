
# import PySimpleGUI as sg

# # Recipe for getting keys, one at a time as they are released
# # If want to use the space bar, then be sure and disable the "default focus"

# layout = [[sg.Text("Press a key or scroll mouse")],
#           [sg.Text("", size=(18, 1), key='text')],
#           [sg.Button("OK", key='OK')]]

# window = sg.Window("Keyboard Test", layout,
#                   return_keyboard_events=True, use_default_focus=False)

# # ---===--- Loop taking in user input --- #
# def EVENT_LOOP():

#     while True:
#         event, values = window.read()
#         print(f'{event=} {values=}')

#         text_elem = window['text']
#         if event in ("OK", None):
#             print(event, "exiting")
#             break
#         # if len(event) == 1:
#         #     text_elem.update(value='%s - %s' % (event, ord(event)))
#         if event is not None:
#             text_elem.update(event)
#         return    
    
#     window.close()

# sg.EVENT_LOOP(EVENT_LOOP)



import PySimpleGUI as sg

# All the stuff inside your window.
layout = [  [sg.Text('Some text on Row 1')],
            [sg.Text('Enter something on Row 2'), sg.InputText()],
            [sg.Text('Enter something on Row 3'), sg.InputText()],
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
