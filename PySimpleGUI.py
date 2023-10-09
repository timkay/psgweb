
import js

class Text():
    def __init__(self, text):
        self._text = text
    def __repr__(self):
        return f'<span>{self._text}</span>'

class InputText():
    def __init__(self):
        pass
    def __repr__(self):
        return f'<input type="text" />'

class Button():
    def __init__(self, text):
        self._text = text
    def __repr__(self):
        return f'<button>{self._text}</button>'

class Window():
    def __init__(self, name, layout):
        self._name = name
        self._layout = layout
        self._html = self.to_html()
        js.jQuery('body').append(self._html)
    def to_html(self):
        html = '<table>'
        for row in self._layout:
            html += '<tr><td>'
            for item in row:
                html += item.__repr__()
            html += '</td></tr>'
        html += '</table>'
        return html
    def __repr__(self):
        return event, values

class EVENT_LOOP():
    def __init__(self, loopfn):
        self._loopfn = loopfn