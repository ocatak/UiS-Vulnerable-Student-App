#!/usr/bin/env python3
"""plc_sim.py - a fake PLC for the lab. Pinned to pymodbus 3.6.9.
Simulates a tiny water-treatment skid exposed over Modbus/TCP with TWO
unit IDs on one listener:
  unit 1 = pump / chlorine-dosing controller
  unit 2 = raw-water intake valve controller
LAB ONLY. Never run against, or on the same network as, a real device.
"""
from pymodbus.server import StartTcpServer
from pymodbus.datastore import (
    ModbusSequentialDataBlock,
    ModbusSlaveContext,     # 3.6 name; renamed ModbusDeviceContext in a later 3.x release
    ModbusServerContext,
)

def unit(hr, co, di, ir):
    return ModbusSlaveContext(
        hr=ModbusSequentialDataBlock(0, hr),   # holding registers  (RW, 16-bit)
        co=ModbusSequentialDataBlock(0, co),   # coils              (RW, 1-bit)
        di=ModbusSequentialDataBlock(0, di),   # discrete inputs    (RO, 1-bit)
        ir=ModbusSequentialDataBlock(0, ir),   # input registers    (RO, 16-bit)
        zero_mode=True,                        # address 0 == first element
    )

# unit 1 - pump/dosing. HR0 pump speed setpoint(rpm), HR1 chlorine ppm x10,
#          HR2/HR3 tank temps; CO0 pump run, CO1 dosing-pump relay, CO2 dosing enable;
#          IR0 flow (L/s), IR1 header pressure (kPa)
pump = unit(hr=[1500, 72, 68, 70, 0, 0, 0, 0, 0, 0],
            co=[1, 0, 1, 0, 0, 0, 0, 0],
            di=[1, 1, 0, 0, 0, 0, 0, 0],
            ir=[213, 198, 55, 0, 0, 0, 0, 0])
# unit 2 - intake valve. HR0 valve open %, CO0 main intake valve (0=closed)
valve = unit(hr=[50, 0, 0, 0, 0, 0, 0, 0, 0, 0],
             co=[0, 1, 0, 0, 0, 0, 0, 0],
             di=[1, 0, 0, 0, 0, 0, 0, 0],
             ir=[12, 0, 0, 0, 0, 0, 0, 0])

context = ModbusServerContext(slaves={1: pump, 2: valve}, single=False)

if __name__ == "__main__":
    print("fake water-treatment PLC on 0.0.0.0:5020  units=[1,2]  NO AUTH")
    StartTcpServer(context=context, address=("0.0.0.0", 5020))
