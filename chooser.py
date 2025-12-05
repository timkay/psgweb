
import sys
print(sys.version)

import PySimpleGUI as sg
from re import sub
# from js import location, console

works = '''
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/pixels

https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Browser_START_HERE_Demo_Programs_Browser
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Demo_Programs_Browser
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/demo_elements
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_All_Elements_Simple.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Keyboard.py
https://gist.githubusercontent.com/KenoLeon/907a4df79e5be20a1ffb37617f00d2e4/raw/de833217fa8b13d542b2a1cff29f82d3cefb1b9b/dispTimeGUI.py
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Invisible_Elements_Pinning.py
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Tabs.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/Demo_Tabs_Simple.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Column_And_Frames.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/frame_demo
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Matplotlib.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/matplotlib
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/pyplot

https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/calculator.py

https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Graph_Drawing.py
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Graph_Drawing_And_Dragging_Figures_2_Windows.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/instrument

https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/barchart
https://raw.githubusercontent.com/chanon-kr/simple_imagui_app/main/gui.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Canvas.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/plot_bmh.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Design_Pattern_Multiple_Windows.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Button_Toggle_Simple_Graphic.py
https://raw.githubusercontent.com/PySimpleGUI/psgresizer/main/psgresizer/psgresizer.py
https://github.com/PySimpleGUI/psgfiglet/blob/main/psgfiglet/psgfiglet.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Emoji_Toolbar_PIL.py

https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_pyfiglet.pyw
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_OpenCV_Webcam_Minimal.py
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_OpenCV_Webcam_ASCII.py
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_OpenCV_Draw_On_Webcam_Image.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/pandas
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/rotlet

https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Graph_Drawing_And_Dragging_Figures.py
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Graph_Noise.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Graph_Bar_Chart_Dual_Axis.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Graph_Custom_Progress_Meter.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Graph_Drag_Rectangle_Super_Simple.py

https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Button_Events_From_Browse.py
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Conways_Game_of_Life.py
https://github.com/realpython/materials/blob/master/hangman-pysimplegui/source_code_final/hangman.py
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Color_Names
'''

broken = '''

https://github.com/MertKalkanci/AI-Game/blob/main/main
https://psgweb.us/github.com/scadam526/coding/blob/main/python/Equation%20Solver/gui
https://psgweb.us/github.com/matrixp666/vocabtrainer/blob/main/src/vocabtrainer/gui
https://psgweb.us/github.com/ike62k/PortraitEyeChecker_OpenCV/blob/main/PortraitEyeChecker/App
https://github.com/Aathish04/medict/blob/master/medict
https://github.com/NetzkroneHD/python-calculator/blob/master/gui
https://github.com/devrafaelsoares/cpf-generator/blob/main/src/main
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_PIL_Use
https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Font_String
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/test
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/camupsidedown

https://github.com/PySimpleGUI/PySimpleGUI/blob/master/DemoPrograms/Demo_Turtle.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/demo_browser

https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/converter.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/graph.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/image_editor.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/notepad.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/oneline.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/snake.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/youtube.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/music/music.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/blob/main/stopwatch/stopwatch.py
https://github.com/clear-code-projects/PySimpleGuiUltimate/tree/main/weather


https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Crossword_Puzzle.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Theme_Change_Your_Windows_Theme.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/motion.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Sudoku.py
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Buttons_Nice_Graphics.py
https://webedit.com/0GZ6h7paIPSfwN6kvMqxv85p9XX2/psgweb.timkay.com/subplot_demo.py
https://raw.githubusercontent.com/PySimpleGUI/psgdemos_private/main/psgdemos/demo_programs/Demo_Multiline_Elem_Input_Justification.py?token=GHSAT0AAAAAACFHITCMDQJHXMC7U4LBCRMSZJYWH3Q
https://github.com/chanon-kr/simple_imagui_app
https://github.com/chanon-kr/simple_imagui_app/blob/main/README.md
https://raw.githubusercontent.com/PySimpleGUI/PySimpleGUI/master/DemoPrograms/Demo_Graph_Drag_Rectangle.py
'''

url_from_name = {}
for urls in [works, broken]:
    list = []
    for url in urls.rstrip().splitlines()[1:]:
        name = ' - '.join(url.split('/')[-2:])
        name = sub(r'\?.*', '', name)
        if url.startswith('https://raw.githubusercontent.com/'):
            name += ' (raw)'
        list.append(name)
        url_from_name[name] = url
    if urls == works:
        works = list
    else:
        broken = list

layout = [
    [sg.Text('Enter the URL of a PySimpleGUI application:')],
    [sg.Text('(The URL should take you to the GitHub page')],
    [sg.Text('or the raw code.)')],
    [sg.Input(k='-URL-', enable_events=True, size=(50, 1)), sg.Button('Go')],
    [sg.Text('OR', justification='c')],
    [sg.Text('Choose a working application:')],
    [sg.Listbox(works, s=(None,20), k='-W-', enable_key_event=True)],
    [sg.Text('Choose a broken application:')],
    [sg.Listbox(broken, k='-B-', enable_key_event=True)],
]

window = sg.Window('PySimpleGUI Web Launcher', layout)

while True:

    event, values = window.read()
    # print(event, values)

    name = None
    url = None

    if event == '-W-':
        name = values['-W-'][0]
    if event == '-B-':
        name = values['-B-'][0]
    if name:
        url = url_from_name[name]

    if event == 'Go' or event == '-URL-':
        url = values['-URL-']

    if url and url.startswith('https://'):
        sg.execute_py_file(url, popout=values['--EVENT--'].get('shiftKey'))

    if event == sg.WIN_CLOSED or event == 'Exit':
        break

window.close()

































