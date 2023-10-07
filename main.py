

# import asyncio

say('Hello from main.py!')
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


import js
import asyncio

async def jsread():
    result = await js.read()
    print(f'result\n{js.JSON.stringify(result, None, 4)}')

def read():
    # See https://stackoverflow.com/a/61331974/24558
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:  # 'RuntimeError: There is no current event loop...'
        loop = None
    
    if loop and loop.is_running():
        print('Async event loop already running. Adding coroutine to the event loop.')
        task = loop.create_task(jsread())
        # ^-- https://docs.python.org/3/library/asyncio-task.html#task-object
        # Optionally, a callback function can be executed when the coroutine completes
        task.add_done_callback(
            lambda t: print(f'Task done with result={t.result()}  << return val of main()'))
    else:
        print('Starting new event loop')
        result = asyncio.run(main())

read()