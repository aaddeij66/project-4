from speed_control import set_speed

 def stop():
 """Stop movement"""
 IN1.write_digital(0)
 IN2.write_digital(0)
 IN3.write_digital(0)
 IN4.write_digital(0)
 set_speed(0, 0)

 def backward(speed):
 """Move backward"""
 IN1.write_digital(0)
 IN2.write_digital(1)

 IN3.write_digital(0)
 IN4.write_digital(1)
 set_speed(speed, speed)

 def left(speed):
 """Turn left"""
 IN1.write_digital(0)
 IN2.write_digital(0)
 IN3.write_digital(1)
 IN4.write_digital(0)
 set_speed(0, speed)

 def right(speed):
 """Turn right"""
 IN1.write_digital(1)
 IN2.write_digital(0)
 IN3.write_digital(0)
 IN4.write_digital(0)
 set_speed(speed, 0)

 # Test: Control movement via direction keys
 while True:
 if accelerometer.get_x() > 200:
 right(512)
 display.show(" ")
 elif accelerometer.get_x() < -200:
 left(512)
 display.show(" ")
 elif accelerometer.get_y() > 200:
 backward(512)
 display.show(" ")
 elif accelerometer.get_y() < -200:
 forward(512)
 display.show(" ")
 else:
 stop()
 display.show(" ")
 sleep(100)