
import js

WIN_CLOSED = 11

class Control():

    __controls = []

    def __init__(self, kwargs):
        self.__controls.append(self)
        self._id = len(self.__controls)
        self._text = ''
        self._key = kwargs.get('key', None)
        self._kwargs = kwargs

    @classmethod
    def dispatch(cls, window, id, event):
        getattr(cls.__controls[id - 1], event.type)(window, id, event)
    
    def to_tag(self, name, attr):
        data = {
            "id": self._id,
        }
        if self._key:
            data['key'] = self._key
        data = ' '.join([f'data-{key}="{data[key]}"' for key in data])
        text = self._text or '\xa0'
        return f'<{name} {data} {attr}>{text}</{name}>'

    def click(self, window, id, event):
        print('ignored click event')

    def keyup(self, window, id, event):
        if window._return_keyboard_events:
            print('ignored keyup event')

    def update(self, **kwargs):
        pass
    
    def value(self):
        pass

class Body(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
        js.jQuery('body').data('id', self._id)
    def keyup(self, window, id, event):
        if window._return_keyboard_events:
            window.process(event.key)

class Text(Control):
    def __init__(self, text, **kwargs):
        super().__init__(kwargs)
        self._text = text
    def update(self, text):
        print(f'update {self._text} --> {text}')
        self._text = text
        js.jQuery(f'[data-key={self._key}]').text(text)
    def __repr__(self):
        return self.to_tag('p', 'class="col-form-label"')

class InputText(Control):
    def __init__(self, **kwargs):
        super().__init__(kwargs)
    def __repr__(self):
        return self.to_tag('input', 'type="text" class="form-control" placeholder="input" aria-label="input" aria-describedby="basic-addon1"')
    def value(self):
        return js.jQuery(f'[data-id={self._id}]').val()

class Button(Control):
    def __init__(self, text, **kwargs):
        super().__init__(kwargs)
        self._text = text

    def click(self, window, id, event):
        elt = js.jQuery(f'button[data-id={self._id}]')
        text = elt.text()
        key = elt.data('key')
        print(f'{text=} {key=}')
        window.process(key or text)

    def __repr__(self):
        return self.to_tag('button', 'type="button" class="btn btn-primary"')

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
        control = self.__control_from_key[key]
        if control is not None:
            return control

    # def __setitem__(self, key, item):
    #     self.__dict__[key] = item

    def add_control(self, control):
        id = control._id
        print(f'window from {id=} {self.__class__.__name__}')
        self._controls.append(control)
        self.__window_from_item_id[id] = self
        self.__control_from_key[control._key] = control

    def to_html(self):
        self.add_control(Body())
        html = f'<div class="card"><div class="card-body"><h5 class="card-title">{self._name}</h5>'
        for row in self._layout:
            for control in row:
                self.add_control(control)
            html += '<div class="input-group">'
            html += ''.join(map(lambda control: control.__repr__(), row))
            html += '</div>'
        html += '</div></div>'
        return html

    @classmethod
    def dispatch_to_all_windows(cls, id, event):
        # window = cls.__window_from_item_id[id]
        # window.dispatch(id, event)
        window = cls.__window_from_item_id[1]
        # print(f'dispatch_to_all_windows {window._id=} {id=} {event=}')
        window.dispatch(id, event)

    def dispatch(self, id, event):
        Control.dispatch(self, id, event)

    def values(self):
        return list(filter(lambda x: x is not None, [control.value() for control in self._controls]))

    def process(self, event):
        self._event = event
        self._values = self.values()
        EVENT_LOOP.dispatch()
    def read(self):
        return self._event, self._values
    def close(self):
        js.jQuery(self._elt).remove()
        print('window closed')

class EVENT_LOOP():
    def __init__(self, loopfn):
        self.__class__._self = self
        self._loopfn = loopfn
    @classmethod
    def dispatch(cls):
        cls._self._loopfn()


































