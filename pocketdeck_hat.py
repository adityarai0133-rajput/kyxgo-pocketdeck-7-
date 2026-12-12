import signal
import sys
import time
from gpiozero import Button, LED


# BCM GPIO pin numbers used on the Kyxgo PocketDeck 7 HAT
BTN1_GPIO = 17  # Physical Pin 11
BTN2_GPIO = 27  # Physical Pin 13
LED1_GPIO = 24  # Physical Pin 18
LED2_GPIO = 25  # Physical Pin 22


def main():
    button_1 = Button(BTN1_GPIO, pull_up=True, bounce_time=0.05)
    button_2 = Button(BTN2_GPIO, pull_up=True, bounce_time=0.05)
    status_led_1 = LED(LED1_GPIO)
    status_led_2 = LED(LED2_GPIO)

    running = True

    def handle_exit(signum, frame):
        nonlocal running
        running = False

    signal.signal(signal.SIGINT, handle_exit)
    signal.signal(signal.SIGTERM, handle_exit)

    def on_button_1():
        status_led_1.toggle()
        state = "ON" if status_led_1.is_lit else "OFF"
        print(f"Button 1 pressed (GPIO{BTN1_GPIO}) -> LED 1 is {state}")

    def on_button_2():
        print(f"Button 2 pressed (GPIO{BTN2_GPIO}) -> Blinking LED 2")
        status_led_2.blink(on_time=0.15, off_time=0.15, n=2, background=True)

    button_1.when_pressed = on_button_1
    button_2.when_pressed = on_button_2

    print("PocketDeck 7 HAT controller started. Press Ctrl+C to stop.")

    # Quick startup check so both status LEDs show life on boot
    status_led_1.on()
    time.sleep(0.15)
    status_led_1.off()
    status_led_2.on()
    time.sleep(0.15)
    status_led_2.off()

    try:
        while running:
            time.sleep(0.2)
    finally:
        status_led_1.off()
        status_led_2.off()
        button_1.close()
        button_2.close()
        status_led_1.close()
        status_led_2.close()
        print("GPIO pins cleaned up. Exiting.")
        sys.exit(0)


if __name__ == "__main__":
    main()
