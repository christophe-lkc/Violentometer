import asyncio
from bleak import BleakScanner

async def scan():
    print("Scanning for nearby BLE devices...")
    devices = await BleakScanner.discover(timeout=1.0, return_adv=True) #Keep enough timeout
    for address, (device, adv_data) in devices.items():
        name = device.name or adv_data.local_name or "Unknown"
        print(f"Name: {name:20} | MAC: {address} | Signal (RSSI): {adv_data.rssi} dBm")

asyncio.run(scan())
