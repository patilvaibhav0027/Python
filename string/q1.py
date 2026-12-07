#december 7 VALUE ADDED

from ctypes import py_object
import ctypes

a = "HELLO"
address1 = id(a)
print(address1)

print(f"Value store in address1 is: {ctypes.cast(address1, py_object).value}")
