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

# def draw_text(font, text, width=80):
#     return pyfiglet.Figlet(font=font, width=width).renderText(text)

# def make_window():
#     selected_font = DEFAULT_FONT
#     LINE_LENGTH = 100
#     MULTILINE_FONT = ('Courier', 12)
#     fonts = pyfiglet.FigletFont.getFonts()
#     try:
#         mline_input = sg.Multiline('PySimpleGUI', size=(40,3), key='-TEXT-TO-SHOW-', no_scrollbar=True, enable_events=True, focus=True)
#     except Exception as e:
#         mline_input = sg.Multiline('PySimpleGUI', size=(40,3), key='-TEXT-TO-SHOW-', enable_events=True, focus=True)

#     column_right = [[sg.Text("Font Name:", size=(10,1)), sg.Input(selected_font, size=(12,1), key='-FONT-NAME-')],
#                     [sg.Text("Text:", size=(10,1)), mline_input, sg.T('Font size for display below'), sg.Combo(list(range(4,20)), 12, enable_events=True,  k='-FONT-SIZE-')],
#                     [sg.Multiline(size=(LINE_LENGTH, 20), key='-OUTPUT-', border_width=0, font=MULTILINE_FONT, expand_x=True, expand_y=True, pad=(40,40), )],
#                     [sg.B('Copy to Clipboard'), sg.B('Change Theme')],]

#     layout = [[sg.Column(column_left, expand_y=False, expand_x=False),  sg.Column(column_right, expand_x=False, expand_y=False,k='-COL R-')],
#               [sg.Button('Exit', right_click_menu=sg.MENU_RIGHT_CLICK_DISABLED), sg.T('PySimpleGUI ver ' + sg.version.split(' ')[0] + ' tkinter ver ' + sg.tclversion_detailed + '  Python ver ' + sys.version, font='Default 8', pad=(0,0))],]
#     layout[-1].append(sg.Sizegrip())

#     window = sg.Window('psgfiglet', layout, resizable=True, finalize=True, right_click_menu=['_', ['Edit Me', 'Copy', 'Exit']], icon=icon)

#     window['-COL R-'].expand(True, True, True)
#     # window['-OUTPUT-'].expand(True, True, False)
#     # window['-FONT-LIST-'].expand(False, False, False)
#     window['-OUTPUT-'].update(draw_text(selected_font, 'PySimpleGUI').strip())
#     return window

# def main():
#     window = make_window()
#     selected_font = DEFAULT_FONT
#     LINE_LENGTH = 100
#     MULTILINE_FONT = ('Courier', 12)
#     fonts = pyfiglet.FigletFont.getFonts()

#     while True:  # Event Loop
#         event, values = window.read()
#         # print(event,values)
#         if event == sg.WIN_CLOSED or event == 'Exit':
#             break
#         if event == '-FONT-SIZE-':
#             MULTILINE_FONT = (MULTILINE_FONT[0], values['-FONT-SIZE-'])
#             window['-OUTPUT-'].update(font=MULTILINE_FONT)
#             window.refresh()
#         elif event == '-FONT-LIST-':
#             # first one is the selected, no multi-select allowed.
#             selected_font = fonts[values['-FONT-LIST-'][0]]
#             window['-FONT-NAME-'].update(selected_font)
#         elif event == 'Edit Me':
#             sg.execute_editor(__file__)
#         if event in ('Show', '-TEXT-TO-SHOW-', '-FONT-SIZE-', '-FONT-LIST-'):
#             text = values['-TEXT-TO-SHOW-']
#             if text.strip() == '':
#                 text = selected_font.strip()
#             # fancy way of detecting the size of the multiline so the window can be resized
#             # line_length = window["-OUTPUT-"].get_size()[0] // sg.Text.char_width_in_pixels(MULTILINE_FONT)
#             line_length = window["-OUTPUT-"].get_size()[0] // sg.tkinter.font.Font(font=MULTILINE_FONT).measure('A')
#             window['-OUTPUT-'].update(draw_text(selected_font, text, line_length).rstrip())
#         if event.startswith('Copy'):
#             sg.clipboard_set(window['-OUTPUT-'].get())
#         elif event == 'Change Theme':
#             if change_theme(window.current_location()):
#                 window.close()
#                 window = make_window()
#     window.close()

# if __name__ == "__main__":
#     # sg.theme('Dark red')
#     sg.theme(sg.user_settings_get_entry('-theme-', sg.theme()))
#     # sg.theme('Dark Gray 13')
#     # sg.theme_input_background_color('#36393F')
#     # sg.theme_background_color('#36393F')
#     # sg.theme_input_text_color('white')
#     icon = b'iVBORw0KGgoAAAANSUhEUgAAAFAAAABQCAMAAAC5zwKfAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAH+UExURf/YAL2gAJB5AMysAP7XAG5dAAAAAAcFAEM4AHxpAPHMALKWACUfABQQAJiAAH9rAEA2AMurAO7JAFJFAMqrACQeACMdALWZAAsJAPbQAKGIAMipAKKJAJqCALebAGtaAAoIAD0zAG9eABgUAEs/AFVIAJV+AHhlAFFEABwXACchAMeoAOC9AKaMAGFSAOzHAAQDAPvUALGVAFlLANCwAN68ADAoAOfDAIl0ACojALOXALqdAGlYALibADcuAJZ/AJ6FAHZjANOyAFNGAA8MADEpAEQ5AAkHAHpnANi2AKyRAAYFAPzVAIBsAEo+AFBDAI95ABANANa1ACAbAPTOAPLMAOTBAE1BACwlABsWACskAEI3AFpMAHFfAIhzAMGjAGVVAAEAAEE3AGNTAKuQAPjSAH1pAB4ZAPPNAK2SAMCiAMWmAN27AIt1APXPACghACEbAL+hAA4LAFRHAHdkAJuDAMmqACYgAEk9AFxNAIFtAI54AI13AAwKAKqQAE9CANKxAKeNAObCAK6TAGxbANy6AHtoAMSmAD81AF1OANW0APnSAOPAAGZWAKmPAO3IAOXBAFhKADoxAOK/AO/KAGBRAIx2ABYSABEOAAUEAJJ7AGRUAHBeAHJgAJyEALmcAFdJAIZxANGxAKOKAAMCADsxACIcALaaAL6gAOG+AFD17/gAAAAJcEhZcwAADsMAAA7DAcdvqGQAAALDSURBVFhH7df5W0xhFAfwS3VHUkpMqQYZ00Ixxq5FIYxMaLFEUhTJMhGFyDItpkRMdtm3/9Lcc78z7oy7vvc+jx/M55fe855zvs/TU93ucAkJ/8acuUk4WSI5hed527zU+ajNSlsQzhOkZ+DGnIWIE2Rm4ZLdomxkibJxzWzxEiSBHfescnIRFLUUHTZ5SJHIR4tJAUKkHOixWIaMGMvRZJC0AhkxCtFlsBIRsZzoMlglJriKiktKxSNBl8FqMWCNcC4rX+sUS34dNVm4xYD1KDnPBqo3ojRsE63zm1EKtmzdxvPbURhWIQZWooSq6h04GZYhBtagNK9WDNyJ0rxdlLcblQXqKHAPKgvspcB9qMzzUh5fhdK8/ZRXfwCleT4KbEBlgYMUeAiVBQ5ToHW/hY2U14TKpOaWliOpFBj3h8zg6LHjcf843aWtJ062nSpoL0vGjBGnkSKro6nzzNkuTOrTjVVl585jVJcibCmrxaQ+PdhSdgGT+vRiS1FJMyb1uYg1RZcwqNNlrMlIv+K08f4+DEY04quSq9iWqLvWf73CK36ffz10bvBtOMkT36IHqgdvpty67RgSila05IXfk+/cxVkbvTOoj/uFkeF7qDTQ/7tMFPLuCyNh/Q9woeYhjao/+ztpRhDw4krRCD0JR1HJG6MscKXhVl5voTA0jkrBI0qKsvuCaMSZ8FTaacKt/qSepKEY9sdTT9CNeDo1bUOXz8OdglGMxXnWXZOT9XyC40Ij+Y6ZAdwKXmBRyUvMyXv1GocozYdUHwZ1msGaijcY1eUtllS9w7AO77GioRjjmnxY0CT9FK3CwKvHbD12VPg/YFiX4DjWFH0MYVSvTzKPZYkhjBkQUvnZTH/GkDGTPunnwD8G2zHA4EvDV6RE5Lo86DHq8gS+Rd6xOr4HfuDapODPntnysV+oEhIS/jsc9xvWwm7SqLETuAAAAABJRU5ErkJggg=='
#     main()