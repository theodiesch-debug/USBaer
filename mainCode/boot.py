import board
import digitalio
import storage
import usb_cdc
import usb_midi
import time

dip = digitalio.DigitalInOut(board.GP12)
dip.direction = digitalio.Direction.INPUT
dip.pull = digitalio.Pull.UP

time.sleep(0.1)

if dip.value == True:
    storage.disable_usb_drive()
    usb_cdc.disable()
    usb_midi.disable()
    storage.remount("/", readonly=False, disable_concurrent_write_protection=True)