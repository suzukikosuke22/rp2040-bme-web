from machine import Pin, I2C
from BME280 import BME280
import time

#I2C通信の設定
i2c = I2C(
    1,
    scl=Pin(3),
    sda=Pin(2),
    freq=10000
)

#初期化
bme = BME280(i2c,address=0x76)

print("BME280 test start")

while True:
    temperature, pressure, humidity = bme.read()

    print("Temperature: {:.2f} C".format(temperature))
    print("Pressure: {:.2f} hPa".format(pressure))
    print("Humidity: {:.2f} %RH".format(humidity))
    print("----------------------")

    time.sleep(1)

