from machine import Pin, UART
from micropyGPS import MicropyGPS
import time

# GPSのUART設定
uart = UART(0, baudrate=9600, rx=Pin(1), tx=None)

# GPS解析ライブラリ
gps = MicropyGPS(9, 'dd')

print("GPS Start")

while True:
    if uart.any():
        data = uart.read()

        if data:
            for char in data:
                gps.update(chr(char))

    # GPS情報を表示
    if gps.fix_stat > 0:
        print("Latitude:", gps.latitude[0])
        print("Longitude:", gps.longitude[0])
        print("Altitude:", gps.altitude)
        print("Satellites:", gps.satellites_in_use)
        print("--------------------")

    time.sleep(1)
