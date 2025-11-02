import serial, curses.ascii


class control_char:
    BACKSPACE = curses.ascii.BS
    TAB = curses.ascii.HT
    CLEAR = curses.ascii.SO
    FORM_FEED = curses.ascii.FF
    CARRIAGE_RETURN = curses.ascii.CR
    SCROLL = curses.ascii.DC2
    BLINK = curses.ascii.NAK


class vfd:
    LENGTH = 40

    def __init__(self, port="/dev/ttyUSB0") -> None:
        self.ser = serial.Serial(
            port, 19200, timeout=0, parity=serial.PARITY_EVEN, stopbits=1
        )
        self.__clear_text = "".join([" "*self.LENGTH*2])

    def write_text(self, text: str) -> None:
        if len(text) > self.LENGTH:
            for chunk in self.__chunk(text, self.LENGTH):
                self.ser.write(chunk.encode("utf_8"))
        else:
            self.ser.write(text.encode("utf_8"))

    def __chunk(self, string: str, number: int):
        for start in range(0, len(string), number):
            yield string[start : start + number]

    def send_control_char(self, char: control_char) -> None:
        self.ser.write(bytes([char]))

    def clear_screen(self) -> None:
        self.send_control_char(control_char.FORM_FEED)
        self.write_text(self.__clear_text)
