            "use strict";
            
            const global_say = globalThis.say
            globalThis.say = (s, ...v) => {
                global_say(s, ...v)
                const elt = $('#console_say_output_parent')
                elt.scrollTop(elt.prop('scrollHeight'))
            }
            
            function deltaTo(a, b) {
                const as = a.search(/\S/)
                const bs = b.search(/\S|$/)
                // say `${{a}}/${{as}} ${{b}}/${{bs}}`
                if (as < 0) return 1000
                return as - bs
            }
            function adjust(delta, line) {
                if (delta < 0) {
                    return line.substr(- delta)
                } else {
                    return ' '.repeat(delta) + line
                }
            }
            
            function massage(file) {
            
                const eventLoopLines = String.raw `
                    def EVENT_LOOP():
                        global window
                        for EVENT_LOOP_AGAIN in (False, True):
                            if EVENT_LOOP_AGAIN: return
                `.trimEnd().split(/\n/).slice(1)
            
                const output = []
                function addOutput(s) {
                    output.push(s)
                    // say `${output[output.length - 1]}`
                }
            
                const lines = file.split(/\r?\n/)
                const globals = []
            
                for (let i = 0; i < lines.length; i++) {
                    const whileTrueLine = lines[i]
            
                    // Copy lines until `while True:`
                    if (whileTrueLine.match(/^\s*while\s*True\s*:\s*(?:\#.*)?$/)) {
                        // whileTrueLine contains the `while True:`
                        i++ // skip `while True:`
                        
                        for (let k = 0; k < 3; k++) {
                            if (!lines[i].match(/^\s*$/)) break
                            i++
                        }
            
                        // add the replacement loop, adjusting eventLoopLines to line
                        // up with `while True:`
                        const delta1 = deltaTo(whileTrueLine, eventLoopLines[0])
                        for (let j = 0; j < eventLoopLines.length; j++) {
                            let eventLoopLine = eventLoopLines[j]
                            const match = eventLoopLine.match(/^(\s*global\s+)/)
                            if (match) {
                                eventLoopLine = match[1] + globals.join(', ')
                                // eventLoopLine = eventLoopLine.replace(/global/, 'nonlocal')
                            }
                            addOutput(adjust(delta1, eventLoopLine))
                        }
            
                        // find the first line that is outside the loop
                        const delta2 = deltaTo(eventLoopLines[eventLoopLines.length - 1], eventLoopLines[1])
                        // say `${{delta2}}`
                        for (; i < lines.length; i++) {
                            const loopLine = lines[i]
                            const delta = deltaTo(loopLine, whileTrueLine)
                            // say `${j} deltaTo(${loopLine}, ${whileTrueLine}) --> ${delta}`
                            // line is in the loop if it is indented further than
                            // the `for True:`
                            if (delta > 0) {
                                addOutput(adjust(delta2, loopLine))
                            } else {
                                const deltax = deltaTo(whileTrueLine, 'x')
                                addOutput(adjust(deltax + 8, 'return'))
            
                                // find remaining lines that are indented same as
                                // `while True:` (whileTrueLine), which include
                                // `window.close()`
            
                                for (; i < lines.length; i++) {
                                    const baseLine = lines[i]
                                    const delta = deltaTo(baseLine, whileTrueLine)
                                    if (delta == 0) {
                                        addOutput(adjust(delta2, baseLine))
                                    }
                                    if (delta || i + 1 == lines.length) {
                                        addOutput(adjust(deltax, 'window.EVENT_LOOP(EVENT_LOOP)'))
                                        break
                                    }
                                }
                                break
                            }
                        }
                        continue
                    }
            
                    addOutput(whileTrueLine)
                    const match = whileTrueLine.match(/^\s*([a-z_][a-z_0-9]*)\s*=/)
                    if (match) {
                        globals.push(match[1])
                    }
                }
                return output.join('\n')
            }
            
            function startPy() {
            
                // full, debug, or pyc
                return import("https://cdn.jsdelivr.net/pyodide/v0.24.1/pyc/pyodide.mjs")
                .then(({loadPyodide}) => loadPyodide({
                    // indexURL: 'https://cdn.jsdelivr.net/pyodide/v0.23.4/pyc',
                    // args: ['-v'],
                    // fullStdLib: true,
                    // packages: ['micropip', 'matplotlib'],
                }))
                .then(pyodide => {
                    pyodide.setStdout({batched: s => say `${s}`})
                    // return Promise.all([
                    //     pyodide.loadPackage('matplotlib'),
                    //     // pyodide.loadPackage('numpy'), // matplotlib loads numpy
                    // ]).then(() => {
                    //     return pyodide
                    // })
                    return pyodide
                })
            
            }
            
            function code(s, ...v) {
                const t = v.reduce((a, v, i) => a + v + s.raw[i + 1], s.raw[0])
                const lines = t.split(/\r?\n/).slice(1)
                const n = Math.min(...lines.map(line => line.match(/^\s*[^\s\#]/)?.[0]?.length - 1 || Infinity), Infinity)
                const u = lines.map(line => line.replace(new RegExp(`^\\s{${n}}`), '')).join('\n')
                return u
            }
            
            function loadFile(url) {
                if (!url.startsWith('http')) {
                    // We need to find root because of routing
                    const parts = location.href.split('/')
                    const base = parts.slice(0, parts[2] === 'webedit.com'? 5:3).join('/')
                    url = `${base}/${url}`
                }
                return fetch(url)
                .then(res => res.text());
            }
            
            let url = 'chooser.py'
            
            const parts = location.pathname.split(/\//)
            parts.splice(0, 1, 'https:/')
            if (location.host === 'webedit.com') parts.splice(1, 2)
            if (parts.length > 2) {
                url = decodeURIComponent(parts.join('/').replace(/%252E|%%2E/g, '.')) + location.search
            }
            $('#view-source').attr('href', url)
            
            $(document).ready(() => {
            
                Promise.all([startPy(), loadFile('PySimpleGUI.py'), loadFile(url)])
                .then(([pyodide, psgpy, mainpy]) => {
            
                    globalThis.pyodide = pyodide
                    if (false) {
                        globalThis.callpy = event => {
                            globalThis.callpyarg = event
                            pyodide.runPython(code `
                                import js
                                window.callback_event_to_py(js.callpyarg)
                            `)
                        }
                    }
                    pyodide.FS.writeFile("PySimpleGUI.py", psgpy, {encoding: "utf8"})
                    massage(mainpy)
                    const mainpy1 = massage(mainpy
                        .replace(/\t/g, '    ')
                        .replace(/^\s*from\s+matplotlib\.backends\..*/m,
                                    'from PySimpleGUI import FigureCanvasTkAgg')
                        .replace(/^\s*matplotlib.use.*?/m, '')
                                    // "matplotlib.use('module://matplotlib.backends.html5_canvas_backend')")
                        // .replace("matplotlib.use('TkAgg')", "matplotlib.use('module://matplotlib_pyodide.wasm_backend')")
                        
                        // .replace('tab 1', 'tab 1 BIGGER and BIGGER')
                        .replace(', size=(NAME_SIZE,1)', '')
                        .replace('normed', 'density')
            
                    )
            
                    $('#view-source').attr('href', url).click(event => {
                        if (event.ctrlKey) {
                            event.preventDefault()
                            $('#editor').show()
                            const editor = ace.edit("editor")
                            editor.setValue(mainpy1, -1)
                            // editor.setTheme("ace/theme/monokai")
                            // editor.session.setMode("ace/mode/python")
                        }
                    })
            
                    // say `${mainpy1}`
                    // mainpy1.split(/\n/).forEach((line, i) => say `${String(i).padStart(5)}  ${line}`)
            
                    if (mainpy.includes(' matplotlib')) {
                        say `importing matplotlib`
                        pyodide.loadPackage('matplotlib')
                        .then(() => {
                            // pyodide.runPython(code `
                            //     import matplotlib
                            //     print('hello')
                            //     #matplotlib.use("module://matplotlib_pyodide.wasm_backend")
                            //     #matplotlib.use('module://matplotlib.backends.html5_canvas_backend')
                            // `)
                            pyodide.runPython(mainpy1)
                        })
                    } else {
                        pyodide.runPython(mainpy1)
                    }
                });
            });
            </script>
            <script>
            customElements.define('progress-bar', class extends HTMLElement {
            
                static observedAttributes = ['range', 'value'];
            
                constructor() {
                    super()
                }
                
                get width() {
                    const width = this.style.width
                    if (!width) return '100%'
                    if (width.endsWith('%')) return width
                    return width + 'px'
                }
                
                get range() {
                    // const range = this.getAttribute('range')
                    const range = this._range
                    const parts = range?.split(/-?[\D]+/)
                    if (!parts?.length) return [0, 10]
                    if (parts.length === 1) return [0, +parts[0]]
                    return [+parts[0], +parts[1]]
                }
                
            
                get value() {
                    // let value = this.getAttribute('value')
                    let value = this._value
                    if (!value?.endsWith('%')) {
                        const [min, max] = this.range
                        value = 100 * (value - min) / (max - min)
                    }
                    const scrollWidth = this.shadowRoot?.querySelectorAll('#bar')[0].scrollWidth
                    return scrollWidth * parseFloat(value) / 100
                }
                
                connectedCallback() {
                    const template = document.createElement('template')
                    template.innerHTML = String.raw `
                        <style>
                            div {
                                display: inline-block;
                                height: 20px;
                                vertical-align: -5px;
                            }
                            #bar {
                                overflow: hidden;
                                background: #d8d8d8;
                                width: ${this.width};
                            }
                            #bar > div {
                                background: #77f;
                            }
                        </style>
                        <div id="bar"><div></div></div>
                    `
                    const elt = template.content
                    this.attachShadow({mode: 'open'}).appendChild(elt)
                    // Have to wait for progress-bar to get rendered before calculating the position
                    // of the progress indicator.
                    setTimeout(() => this.attributeChangedCallback('value', undefined, this._value), 0)
            
                    const demo = this.getAttribute('demo')
                    if (this.hasAttribute('demo') &&  demo !== 'no' && demo !== 'false' && demo !== 'off') {
                        setInterval(tick, 100)
                    }
                }
                
                disconnectedCallback() {
                }
                
                attributeChangedCallback(attrName, oldVal, newVal) {
                    this[`_${attrName}`] = newVal
                    if (!this.shadowRoot) return
                    if (attrName === 'range') {
                    }
                    if (attrName === 'value') {
                        this.shadowRoot.querySelectorAll('#bar > div').forEach(div => div.style = `width: ${this.value}px`)
                    }
                }
            })
            
            let progress = 0
            const tick = () => {
                if (progress > 100) progress = 0
                document.querySelectorAll('progress-bar').forEach(div => div.setAttribute('value', progress + '%'))
                progress += 4
            }
