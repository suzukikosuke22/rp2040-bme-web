from machine import Pin, I2C
from bno055 import BNO055
import time

time.sleep(1)

# I2C設定
i2c = I2C(1, scl=Pin(3), sda=Pin(2), freq=100000)

# BNO055初期化
bno = BNO055(i2c)

while True:
    accel = bno.accel()
    gyro = bno.gyro()
    euler = bno.euler()

    print("加速度:", accel)
    print("ジャイロ:", gyro)
    print("姿勢角:", euler)
    print("--------------------")

    time.sleep(0.5)
