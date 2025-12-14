from luma.led_matrix.device import max7219
from luma.core.interface.serial import spi, noop
from luma.core.render import canvas
from time import sleep
from datetime import datetime

# Setup serial interface
# For a single device:
serial = spi(port=0, device=0, gpio=noop(), cascaded=4)

# For multiple cascaded devices (e.g., 4 devices in a row):
# serial = spi(port=0, device=0, gpio=noop(), cascaded=4)

# Create device instance
#device = max7219(serial, cascaded=4, block_orientation=-90, rotate=0, pcb_orientation=0)
device = max7219(serial, cascaded=4, block_orientation=-90, rotate=0, pcb_orientation=0)
# Example: Display text
with canvas(device) as draw:
    draw.text((0, -2), "Hello", fill="white")

sleep(2)

# Example: Scrolling text
try:
    while True:
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        message = current_time
        for i in range(len(message) * 8):
            with canvas(device) as draw:
                draw.text((device.width - i, -2), message, fill="white")
            sleep(0.1)
except KeyboardInterrupt:
    lcd.clear()
# Clear the display
    device.clear()