
import js

WIN_CLOSED = 11
MENU_RIGHT_CLICK_EDITME_VER_EXIT = 12

Print = print

def theme_list():
    return ['a', 'b', 'c']
    
def theme(name=None):
    return 'a'

class Control():

    __controls = []

    def __init__(self, kwargs):
        self.__controls.append(self)
        self._id = len(self.__controls)
        self._text = ''
        self._key = kwargs.get('key', kwargs.get('k', None))
        self._kwargs = kwargs

    @classmethod
    def dispatch(cls, window, id, event):
        getattr(cls.__controls[id - 1], event.type)(window, id, event)
    
    def to_tag(self, name, attr, text = None):
        data = {
            "id": self._id,
        }
        if self._key:
            data['key'] = self._key
        data = ' '.join([f'data-{key}="{data[key]}"' for key in data])
        text = text or self._text or '' #or '\xa0'
        return f'<{name} {data} {attr}>{text}</{name}>'

    def click(self, window, id, event):
        print('ignored click event')

    def change(self, window, id, event):
        print('ignored change event')


    def keyup(self, window, id, event):
        if window._return_keyboard_events:
            print('ignored keyup event')

    def mousewheel(self, window, id, event):
        if window._return_keyboard_events:
            print('ignored mousewheel event')

    def update(self, **kwargs):
        pass
    
    def value(self):
        pass

class Body(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
        # add data-id=N to the document body,
        # so that events find their way to a control
        js.jQuery('body').data('id', self._id)
    def keyup(self, window, id, event):
        if window._return_keyboard_events:
            window.process(event.key)
    def mousewheel(self, window, id, event):
        if window._return_keyboard_events:
            window.process('wheel')

class Text(Control):
    def __init__(self, text, **kwargs):
        super().__init__(kwargs)
        self._text = text
    def update(self, text):
        print(f'update {self._text} --> {text}')
        self._text = text
        js.jQuery(f'[data-key={self._key}]').text(text)
    def __repr__(self):
        return self.to_tag('div', 'class="nowrap"')

class InputText(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def __repr__(self):
        return self.to_tag('input', 'type="text" placeholder="input"')
    def value(self):
        return js.jQuery(f'[data-id={self._id}]').val()

Input = InputText

class Button(Control):
    def __init__(self, text, **kwargs):
        super().__init__(kwargs)
        self._text = text

    def click(self, window, id, event):
        elt = js.jQuery(f'button[data-id={self._id}]')
        window.process(elt.data('key') or elt.text())

    def __repr__(self):
        return self.to_tag('button', 'type="button"')

class Multiline(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def __repr__(self):
        return self.to_tag('textarea', 'placeholder="multiline\ninput"')
    def value(self):
        return js.jQuery(f'[data-id={self._id}]').val()

class Output(Multiline):
    def __repr__(self):
        return self.to_tag('textarea', 'disabled')
    def value(self):
        pass

class Combo(Control):
    def __init__(self, values, **kwargs):
        super().__init__(kwargs)
        self._values = values
    def __repr__(self):
        options = ''.join([self.to_tag('option', '', value) for value in self._values])
        return self.to_tag('select', 'placeholder="input"', options)
    def value(self):
        return js.jQuery(f'[data-id={self._id}]').val()

OptionMenu = Combo

class Checkbox(Control):
    def __init__(self, text, **kwargs):
        super().__init__(kwargs)
        self._text = text
    def __repr__(self):
        return f'<label class="nowrap"><input type="checkbox" data-id="{self._id}"> {self._text}</label>'
    def value(self):
        return js.jQuery(f':checked[data-id={self._id}]').length > 0

class Radio(Control):
    def __init__(self, text, group_id, **kwargs):
        super().__init__(kwargs)
        self._text = text
        self._group_id = group_id
    def __repr__(self):
        return f'<label class="nowrap"><input type="radio" name="{self._group_id}" data-id="{self._id}"> {self._text}</label>'
    def value(self):
        return js.jQuery(f':checked[data-id={self._id}]').length > 0

class ProgressBar(Control):
    def __init__(self, max_value, **kwargs):
        super().__init__(kwargs)
    def __repr__(self):
        return f'<progress-bar width="100"></progress-bar>'

class Push(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def __repr__(self):
        return f'<div class="push"></div>'

class Wrap(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def __repr__(self):
        return f'<div class="wrap"></div>'

class Column(Control):
    def __init__(self, list, **kwargs):
        super().__init__(kwargs)
        self._list = list
    def __repr__(self, html = ''):
        html += '<div class="column">'
        for row in self._list:
            html += '<div class="row">'
            html += ''.join(map(lambda control: control.__repr__(), row))
            html += '</div>' #row
        html += '</div>' #column
        return html

Col = Column

class Window():

    __windows = []
    __window_from_item_id = {}
    __control_from_key = {}

    def __init__(self, name, layout, **kwargs):
        self.__windows.append(self)
        self._id = len(self.__windows)
        self._name = name
        self._layout = layout
        self._return_keyboard_events = kwargs.get('return_keyboard_events', False)
        self._controls = []
        self._html = self.to_html()
        self._elt = js.jQuery('#root').html(self._html)

    def __getitem__(self, key):
        control = self.__control_from_key.get(key)
        if control is not None:
            return control

    # def __setitem__(self, key, item):
    #     self.__dict__[key] = item

    def add_control(self, control):
        id = control._id
        self._controls.append(control)
        self.__window_from_item_id[id] = self
        self.__control_from_key[control._key] = control

    def add_controls(self, list):
        for row in self._layout:
            for control in row:
                self.add_control(control)

    def to_html(self):
        self.add_control(Body())
        html = ''
        html += '<div class="window">'
        html += f'<div class="title">{self._name}</div>'
        html += '<div class="body">'
        # html += to_html(self._layout)
        for row in self._layout:
            html += '<div class="row">'
            html += ''.join(map(lambda control: control.__repr__(), row))
            html += '</div>'
        html += '</div>' #body
        html += '</div>' #window
        return html

    @classmethod
    def dispatch_to_all_windows(cls, id, event):
        # window = cls.__window_from_item_id[id]
        # window.dispatch(id, event)
        try:
            window = cls.__window_from_item_id[1]
            # print(f'dispatch_to_all_windows {window._id=} {id=} {event=}')
            window.dispatch(id, event)
        except:
            print(f'no window found')

    def dispatch(self, id, event):
        Control.dispatch(self, id, event)

    def values(self):
        index = 0
        values = {}
        for control in self._controls:
            key = control._key
            value = control.value()
            if key:
                values[key] = value
            else:
                if value is not None:
                    values[index] = value
                    index += 1
        return values
        return list(filter(lambda x: x is not None, [control.value() for control in self._controls]))

    def process(self, event):
        self._event = event
        self._values = self.values()
        # print(f'process({self._event=} {self._values=})')
        EVENT_LOOP.dispatch()

    def read(self):
        return self._event, self._values

    def close(self):
        js.jQuery(self._elt).remove()
        print('window closed')

# See https://pyodide.org/en/stable/usage/faq.html#how-can-i-use-a-python-function-as-an-event-handler
class EVENT_LOOP():
    def __init__(self, loopfn):
        self.__class__.__self = self
        self._loopfn = loopfn
    @classmethod
    def dispatch(cls):
        # print('calling loopfn', cls.__self._loopfn)
        cls.__self._loopfn()


def running_trinket():
    return False































