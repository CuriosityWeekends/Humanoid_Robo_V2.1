from machine import Pin, PWM
import sys, select, time

servo = PWM(Pin(16))
servo.freq(50)

def move_servo(angle):
    servo_angle = 90 + angle
    servo_angle = max(0, min(180, servo_angle))
    duty = int(1000 + (servo_angle / 180) * 8000)
    servo.duty_u16(duty)

current_angle = 0
move_servo(current_angle)

print("🤖 Humanoid Head Controller Ready")

while True:
    if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
        data = sys.stdin.readline().strip()
        if data.startswith("ANGLE"):
            try:
                target_angle = int(data.split()[1])
                target_angle = max(-90, min(90, target_angle))
                current_angle = target_angle
                move_servo(current_angle)
            except Exception as e:
                print("Invalid command:", e)
    time.sleep(0.02)

