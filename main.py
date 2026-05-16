# Test Funk / radio
# V1
# pfr / 16.5.2026

radio.set_group(1)

def on_button_pressed_a():
    print("A: send str/val")
    basic.show_number(4)
    music.ring_tone(262)
    pause(1000)
    music.stop_all_sounds()
    radio.send_string("test")
    radio.send_value("name", 2)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    print("B: send nr")
    radio.send_number(5)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_received_number(receivedNumber):
    signal = radio.received_packet(RadioPacketProperty.SIGNAL_STRENGTH)
    print("signal: "+ signal)
    print("receiced nr: "+receivedNumber)
    basic.show_number(receivedNumber)
radio.on_received_number(on_received_number)

def on_received_buffer(receivedBuffer):
    pass
    
def on_received_string(receivedString):
    print("received str: "+receivedString)
    music.play(music.tone_playable(349, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    #basic.show_string(receivedString)
radio.on_received_string(on_received_string)

def on_received_value(name, value):
    print("received val: "+name+"; "+value)
    #basic.show_number(value)
    #basic.show_string(name)
    #basic.show_number(value)
radio.on_received_value(on_received_value)

def on_forever():
    test = 0
    if test:
        basic.show_number(2)
basic.forever(on_forever)
