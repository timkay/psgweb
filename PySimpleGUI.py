
import js

WIN_CLOSED = 11

class Control():

    __controls = []

    def __init__(self):
        self.__controls.append(self)
        self._id = len(self.__controls)
        print(f'added control {self._id} {self.__class__.__name__}')

    @classmethod
    def dispatch(cls, window, id, event):
        getattr(cls.__controls[id - 1], event.type)(window, id, event)

    def click(self, window, id, event):
        pass

class Text(Control):
    def __init__(self, text):
        self._text = text
        super().__init__()
    def __repr__(self):
        return f'<span data-id={self._id} class="input-group-text">{self._text}</span>'

class InputText(Control):
    def __init__(self):
        super().__init__()
    def __repr__(self):
        return f'<input data-id={self._id} type="text" class="form-control" placeholder="input" aria-label="Username" aria-describedby="basic-addon1" />'

class Button(Control):
    def __init__(self, text):
        self._text = text
        super().__init__()

    def click(self, window, id, event):
        text = js.jQuery(f'button[data-id={self._id}]').text()
        print('button click', text)
        window.process(text, ['foo'])

    def __repr__(self):
        return f'<button data-id={self._id} type="button" class="btn btn-primary">{self._text}</button>'

class Window():

    __window_from_item_id = {}

    def __init__(self, name, layout):
        self._name = name
        self._layout = layout
        self._html = self.to_html()
        js.jQuery('#root').html(self._html)
        # js.jQuery('#root').on('click', self.click)
        # print(self.click)
    def to_html(self):
        html = f'<div class="card"><div class="card-body"><h5 class="card-title">{self._name}</h5>'
        for row in self._layout:
            for item in row:
                self.__window_from_item_id[item._id] = self
            html += '<div class="input-group">'
            html += ''.join(map(lambda item: item.__repr__(), row))
            html += '</div>'
        html += '</div></div>'
        return html

    @classmethod
    def dispatch_to_all_windows(cls, id, event):
        window = cls.__window_from_item_id[id]
        window.dispatch(id, event)

    def dispatch(self, id, event):
        print('dispatch to window')
        print('dispatch', id, event.type)
        Control.dispatch(self, id, event)

    def process(self, event, values):
        self._event = event
        self._values = values
        EVENT_LOOP.dispatch()
    def read(self):
        return self._event, self._values

class EVENT_LOOP():
    def __init__(self, loopfn):
        self.__class__._self = self
        self._loopfn = loopfn
    @classmethod
    def dispatch(cls):
        cls._self._loopfn()


































