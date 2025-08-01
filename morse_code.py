import gpiozero
import gpiozero.pins.lgpio
import lgpio
import time
import json

def __patched_init(self, chip=None):
    gpiozero.pins.lgpio.LGPIOFactory.__bases__[0].__init__(self)
    chip = 0
    self._handle = lgpio.gpiochip_open(chip)
    self._chip = chip
    self.pin_class = gpiozero.pins.lgpio.LGPIOPin

gpiozero.pins.lgpio.LGPIOFactory.__init__ = __patched_init

morse_dic = {}
speed = 0.1
led = gpiozero.LED(17)

with open('morse.json', 'r') as file:
    morse_dic = json.load(file)

text = input("Input your text: ")

for char in text:
    char = char.lower()

    if(char == ' '):
        led.off()
        print('word end')
        time.sleep(7*speed)
        continue
    else:
        if char in morse_dic:
            for action in morse_dic[char]:
                if(action == "dot"):
                    led.on()
                    print('dot')
                    time.sleep(speed)
                elif(action == "dash"):
                    led.on()
                    print('dash')
                    time.sleep(3*speed)

                led.off()
                time.sleep(speed)
            
            print('letter end')
            time.sleep(3*speed)
        else:
            print(char + " not found in dictionary. Could not translate.")
