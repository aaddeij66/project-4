from direction_control import *
 from microbit import i2c

 # Initialize camera (OV7670)
 i2c.init(freq=100000, sda=pin20, scl=pin21)

 def read_camera_data():
 """Read camera guide line data"""

 # Simplified logic: Detect black guide line position
 i2c.write(0x42, b’\x01’)
 data = i2c.read(0x42, 2)
 return data[0] # Return deviation value (0-255)

 def follow_path(speed):
 """Follow guide line"""
 while True:
 deviation = read_camera_data()
 if deviation < 80:
 left(speed) # Left deviation, correct with right turn
 sleep(50)
 elif deviation > 175:
 right(speed) # Right deviation, correct with left turn
 else:
 forward(speed) # Centered, move straight
 if button_a.is_pressed():
 stop()
 break

 # Test: Press button A to start path following
 display.show("P")
 while True:
 if button_a.is_pressed():
 follow_path(400)
 sleep(100)