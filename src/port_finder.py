# decompyle3 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.9.6 (default, Oct 17 2025, 17:15:53) 
# [Clang 17.0.0 (clang-1700.4.4.1)]
# Embedded file name: <frozen port_finder>
import serial, serial.tools.list_ports

def portuBul():
    O0O0OOO0O0OOOOOOO = []
    O00OO000OOOOOOO00 = list(serial.tools.list_ports.comports())
    O0O0OOO0O0OOOOOOO.append(" ")
    if O00OO000OOOOOOO00:
        for O0OOOOO00OOO00O00 in O00OO000OOOOOOO00:
            O0OOOOO00OOO00O00 = str(O0OOOOO00OOO00O00).split()[0]
            O0O0OOO0O0OOOOOOO.append(O0OOOOO00OOO00O00)

        return O0O0OOO0O0OOOOOOO
    return False
