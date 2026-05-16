//  Test Funk / radio
//  V1
//  pfr / 16.5.2026
radio.setGroup(1)
input.onButtonPressed(Button.A, function on_button_pressed_a() {
    console.log("A: send str/val")
    basic.showNumber(4)
    music.ringTone(262)
    pause(1000)
    music.stopAllSounds()
    radio.sendString("test")
    radio.sendValue("name", 2)
})
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    console.log("B: send nr")
    radio.sendNumber(5)
})
radio.onReceivedNumber(function on_received_number(receivedNumber: number) {
    let signal = radio.receivedPacket(RadioPacketProperty.SignalStrength)
    console.log("signal: " + signal)
    console.log("receiced nr: " + receivedNumber)
    basic.showNumber(receivedNumber)
})
function on_received_buffer(receivedBuffer: any) {
    
}

// basic.show_string(receivedString)
radio.onReceivedString(function on_received_string(receivedString: string) {
    console.log("received str: " + receivedString)
    music.play(music.tonePlayable(349, music.beat(BeatFraction.Whole)), music.PlaybackMode.UntilDone)
})
// basic.show_number(value)
// basic.show_string(name)
// basic.show_number(value)
radio.onReceivedValue(function on_received_value(name: string, value: number) {
    console.log("received val: " + name + "; " + value)
})
basic.forever(function on_forever() {
    let test = 0
    if (test) {
        basic.showNumber(2)
    }
    
})
