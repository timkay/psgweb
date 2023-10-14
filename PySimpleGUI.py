
from js import jQuery
from pyodide.ffi import create_proxy

WIN_CLOSED = 11
MENU_RIGHT_CLICK_EDITME_VER_EXIT = 12

Print = print
    
def theme(name=None):
    return 'Default Theme'

def theme_list():
    return [theme(), 'Theme 2', 'Theme 3']

def running_trinket():
    return False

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
        return
        print('ignored click event')

    def change(self, window, id, event):
        return
        print('ignored change event')


    def keyup(self, window, id, event):
        if window._return_keyboard_events:
            print('ignored keyup event')

    def mousewheel(self, window, id, event):
        if window._return_keyboard_events:
            print('ignored mousewheel event')

    def update(self, **kwargs):
        print('ignored update')
    
    def value(self):
        pass

    # By default, a control has only one (key, value), and we know what the key
    # is. Get the value from the control itself. The Column control overloads
    # values() to recurse.
    def values(self):
        return [(self._key, self.value())]

class Body(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
        # add data-id=N to the document body,
        # so that events find their way to a control
        jQuery('body').data('id', self._id)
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
        self._text = text
        jQuery(f'[data-key={self._key}]').text(text)
    def to_html(self):
        return self.to_tag('div', 'class="nowrap"')

T = Text

class InputText(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def to_html(self):
        return self.to_tag('input', 'type="text" placeholder="input"')
    def value(self):
        return jQuery(f'[data-id={self._id}]').val()

Input = InputText

class Link(Control):
    def __init__(self, href, text, **kwargs):
        super().__init__(kwargs)
        self._href = href
        self._text = text
    def update(self, text):
        self._text = text
        jQuery(f'[data-key={self._key}]').text(text)
    def to_html(self):
        return self.to_tag('a', f'class="nowrap" href="{self._href}"', self._text)
    def click(self, window, id, event):
        import js
        path = event.target.toString()
        print('click in Link', js.location.host, path)
        if (path.startswith(js.location.origin)):
            event.preventDefault()
        else:
            pass

class Button(Control):
    def __init__(self, text, **kwargs):
        super().__init__(kwargs)
        self._text = text

    def click(self, window, id, event):
        elt = jQuery(f'button[data-id={self._id}]')
        window.process(elt.data('key') or elt.text())

    def to_html(self):
        return self.to_tag('button', 'type="button"')

class Listbox(Control):
    def __init__(self, list, **kwargs):
        super().__init__(kwargs)
        self._list = list
    def to_html(self):
        w, h = self._kwargs.get('s', (10, 1))
        options = [f'<option>{item}</option>' for item in self._list]
        return self.to_tag('select', f'size="{h}"', ''.join(options))
    def value(self):
        return jQuery(f'[data-id={self._id}]').val()
    def change(self, event):
        print('changed!')

class Multiline(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def to_html(self):
        return self.to_tag('textarea', 'placeholder="multiline\ninput"')
    def value(self):
        return jQuery(f'[data-id={self._id}]').val()

class Output(Multiline):
    def to_html(self):
        return self.to_tag('textarea', 'disabled')
    def value(self):
        pass

class Combo(Control):
    def __init__(self, values, **kwargs):
        super().__init__(kwargs)
        self._values = values
    def to_html(self):
        id = f'datalist-{self._id}'
        options = ''.join([self.to_tag('option', '', value) for value in self._values])
        default = self._kwargs.get('default_value')
        default = f'value="{default}"' if default else ''
        return self.to_tag('input', f'list="{id}" {default}') + self.to_tag('datalist', f'id="{id}"', options)
    def value(self):
        return jQuery(f'[data-id={self._id}]').val()

OptionMenu = Combo

class Slider(Control):
    def __init__(self, range, **kwargs):
        super().__init__(kwargs)
        self._min, self._max = range
    def to_html(self):
        return self.to_tag('input', f'type="range" min="{self._min}" max="{self._max}"')
    def value(self):
        return jQuery(f'[data-id={self._id}]').val()

class Checkbox(Control):
    def __init__(self, text, **kwargs):
        super().__init__(kwargs)
        self._text = text
    def to_html(self):
        return f'<label class="nowrap"><input type="checkbox" data-id="{self._id}"> {self._text}</label>'
    def value(self):
        return jQuery(f':checked[data-id={self._id}]').length > 0

class Radio(Control):
    def __init__(self, text, group_id, **kwargs):
        super().__init__(kwargs)
        self._text = text
        self._group_id = group_id
    def to_html(self):
        return f'<label class="nowrap"><input type="radio" name="{self._group_id}" data-id="{self._id}"> {self._text}</label>'
    def value(self):
        return jQuery(f':checked[data-id={self._id}]').length > 0

class ProgressBar(Control):
    def __init__(self, max_value, **kwargs):
        super().__init__(kwargs)
    def to_html(self):
        return f'<progress-bar width="100" demo style="width: 100%"></progress-bar>'

class HSep(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def to_html(self):
        return f'<hr style="width: 100%" />'

class Push(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def to_html(self):
        return f'<div class="push"></div>'

class Wrap(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def to_html(self):
        return f'<div class="wrap"></div>'

class Column(Control):
    def __init__(self, layout, **kwargs):
        super().__init__(kwargs)
        self._layout = layout
    def to_html(self, html = ''):
        html += '<div class="column">'
        for row in self._layout:
            html += '<div class="row">'
            html += ''.join(map(lambda control: control.to_html(), row))
            html += '</div>' #row
        html += '</div>' #column
        return html
    def values(self):
        values = []
        for row in self._layout:
            for control in row:
                values.append(control.values())
        return values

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
        self._elt = jQuery('#root').html(self._html)
        self.add_controls(self._layout)
        self.listen()

    def __getitem__(self, key):
        control = self.__control_from_key.get(key)
        if control is not None:
            return control

    # def __setitem__(self, key, item):
    #     self.__dict__[key] = item

    def callback(self, event):
        id = jQuery(event.target).data('id')
        print(f'{event.type=} {id=}')
        self.dispatch(id, event)

    def listen(self):
        self._callback = create_proxy(lambda event: self.callback(event))
        jQuery('body').on('click change keyup mousewheel', self._callback)

    def close(self):
        if self._callback:
            jQuery('body').off('click', self._callback)
            self._callback.destroy()
            self._callback = None
        jQuery(self._elt).remove()
        print('window closed')

    def add_control(self, control):
        self._controls.append(control)
        self.__window_from_item_id[control._id] = self
        self.__control_from_key[control._key] = control

    def add_controls(self, list):
        for row in list:
            for control in row:
                if hasattr(control, '_layout'):
                    self.add_controls(control._layout)
                else:
                    self.add_control(control)

    def values(self):
        index = 0
        values = {}
        for control in self._controls:
            # key = control._key
            # value = control.value()
            results = control.values()
            if results:
                for key, value in results:
                    if key:
                        values[key] = value
                    else:
                        if value is not None:
                            values[index] = value
                            index += 1
        return values

    def to_html(self):
        html = ''
        html += '<div class="window">'
        html += f'<div class="title">{self._name}</div>'
        html += '<div class="body">'
        # html += to_html(self._layout)
        for row in self._layout:
            html += '<div class="row">'
            html += ''.join(map(lambda control: control.to_html(), row))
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

    def process(self, event):
        self._event = event
        self._values = self.values()
        EVENT_LOOP.dispatch()

    def read(self):
        return self._event, self._values

# See https://pyodide.org/en/stable/usage/faq.html#how-can-i-use-a-python-function-as-an-event-handler
class EVENT_LOOP():
    def __init__(self, loopfn):
        self.__class__.__self = self
        self._loopfn = loopfn
    @classmethod
    def dispatch(cls):
        cls.__self._loopfn()
































