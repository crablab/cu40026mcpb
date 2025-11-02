# CU40026MCPD VFD Display Driver

A basic Python driver for controlling the CU40026MCPD VFD display via UART. 

You need a USB to UART adapter to connect the display to your computer. 

Some of the control characters are ignored by some displays. 

You can find the datasheet and more information about driving these displays
via parallel at: https://blog.crablab.uk/cu40026mcpb/

## Usage

```python
from vfd.main import vfd

# Initialize the display (specify the correct port)
display = vfd(port="/dev/ttyUSB0")
display.clear_screen()
display.write_text("Hello, World!")
```