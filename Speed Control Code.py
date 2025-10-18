from microbit import *
 import machine

 # Initialize motor pins
 ENA = pin0 # Left motor enable
ENB = pin1 # Right motor enable
 IN1 = pin2 # Left motor forward

 IN2 = pin3 # Left motor reverse
 IN3 = pin4 # Right motor forward
 IN4 = pin5 # Right motor reverse

 # Set PWM frequency
 ENA.set_analog_period(20)
 ENB.set_analog_period(20)

 def set_speed(left_speed, right_speed):
 """Set left and right motor speed (0-1023)"""
 ENA.write_analog(left_speed)
 ENB.write_analog(right_speed)

 def forward(speed):
 """Move forward"""
 IN1.write_digital(1)
 IN2.write_digital(0)
 IN3.write_digital(1)
 IN4.write_digital(0)
 set_speed(speed, speed)

 # Test: Press button A to accelerate, button B to decelerate
 current_speed = 512 # Initial speed (50% duty cycle)
 while True:
 if button_a.is_pressed() and current_speed < 1023:
 current_speed += 100
 sleep(100)
 if button_b.is_pressed() and current_speed > 0:
 current_speed -= 100
 sleep(100)
 forward(current_speed)
 display.scroll(f"Speed:{current_speed}")