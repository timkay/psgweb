#!/usr/bin/env python
import PySimpleGUI as sg
import pandas as pd

# Yet another example of showing CSV data in Table

def table_example():

    data = [['sample', 'table', 'data'], ['second row', 'second column', 'Hello, World!']]

    layout = [
        [sg.InputText('File', key='-FILE-'), sg.FileBrowse()],
        [sg.Checkbox('File has columns names', key='-NAMES-', enable_events=True)],
        [sg.Table(values=data, headings=None, display_row_numbers=True, auto_size_columns=False, num_rows=min(25, len(data)), key='-TABLE-')],
    ]

    window = sg.Window('Table', layout, grab_anywhere=False)

    while True:
        event, values = window.read()
        # print(event, values)
        if event == sg.WIN_CLOSED:
            break
        if event == '-FILE-' or event == '-NAMES-':
            if values['-FILE-']:
                # Header=None means you directly pass the columns names to the dataframe
                df = pd.read_csv(values['-FILE-'], engine='python', header=None)
                data = df.values.tolist()               # read everything into a list of rows
            if values['-NAMES-']:                   # Check if you named your columns in the csv
                window['-TABLE-'].update(data[1:], headings=data[0], num_rows=min(25, len(data)))
            else:
                # Creates columns names for each column ('column0', 'column1', etc)
                headings = ['Column' + str(x + 1) for x in range(len(data[0]))]
                window['-TABLE-'].update(data, headings, num_rows=min(25, len(data)))

    window.close()


table_example()