

# import asyncio

print('Hello from main.py!')
a = 3 + 70
print(f'{a=}')

import js

proxy = js.eval("""
    ({
        a: 7,
        b: 9,
        $c: 11,
    })
""")
obj = proxy.to_py()
print(obj)

print('''Try this:

import js

async def read():
    await js.read()

read()

Then click the Go button.''')


import js
import asyncio

async def read():
    await js.read()

# See https://stackoverflow.com/a/61331974/24558
try:
    loop = asyncio.get_running_loop()
except RuntimeError:  # 'RuntimeError: There is no current event loop...'
    loop = None

if loop and loop.is_running():
    print('Async event loop already running. Adding coroutine to the event loop.')
    tsk = loop.create_task(read())
    # ^-- https://docs.python.org/3/library/asyncio-task.html#task-object
    # Optionally, a callback function can be executed when the coroutine completes
    tsk.add_done_callback(
        lambda t: print(f'Task done with result={t.result()}  << return val of main()'))
else:
    print('Starting new event loop')
    result = asyncio.run(main())
