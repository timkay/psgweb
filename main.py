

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
print(f'{obj=}')

print('before')
read()
print('after')
