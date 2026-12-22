#!/usr/bin/env python3
"""enum_units.py - find which Modbus unit IDs answer. pymodbus 3.6.9."""
from pymodbus.client import ModbusTcpClient
c = ModbusTcpClient("127.0.0.1", port=5020, timeout=1); c.connect()
for uid in range(1, 11):
    rr = c.read_holding_registers(0, count=1, slave=uid)
    if rr.isError():
        print(f"unit {uid:3d}: -- no / error response")
    else:
        print(f"unit {uid:3d}: ALIVE   HR0={rr.registers[0]}")
c.close()
