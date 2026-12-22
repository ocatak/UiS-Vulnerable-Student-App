# Modbus/TCP lab (Chapter 16 — OT/ICS)

A self-contained **fake PLC** (water-treatment skid) spoken to over Modbus/TCP.
LAB ONLY: never run this against, or on the same network as, a real device.

## Run the simulator
    docker compose up --build        # serves unit IDs 1 and 2 on tcp/5020
Or without Docker (pinned version matters — see below):
    python3 -m venv venv && . venv/bin/activate
    pip install -r requirements.txt  # pymodbus==3.6.9
    python plc_sim.py

## Attack it (from the same host, or Kali on the sealed lab net)
    pip install pymodbus==3.6.9
    python enum_units.py     # find which unit IDs answer
    python attack.py         # read every register, write a setpoint, flip a coil

## pymodbus API drift (why we pin 3.6.9)
The datastore/client API changed repeatedly inside the 3.x line:
  * <=3.6  : ModbusSlaveContext, zero_mode=, client slave=,       count positional
  * 3.9    : ModbusSlaveContext, NO zero_mode,  client slave=,    count keyword-only
  * 3.11   : ModbusDeviceContext, client device_id=
  * 3.16   : ModbusSequentialDataBlock(0, ...) raises (address must be >=1)
Pinning 3.6.9 keeps this lab's code and its printed output in exact agreement.
