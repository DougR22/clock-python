# Python Digital Clock

[clock.py](clock.py) is a borderless Tkinter desktop clock. It shows the local time in 24-hour `HH:mm:ss` format, followed by a three-letter English weekday and a month/day date without leading zeros. For example, `14:05:09  Sun 2/4`.

Code was generated in VS Code by Codex GPT-6.2 Sol with Medium reasoning effort.  It was given Clock.java as input.

## Requirements and launch

Use Python 3 with Tkinter and a graphical desktop. Tkinter is included with the standard Python installer for Windows when Tcl/Tk support is selected. The clock uses only the Python standard library.

Open a terminal in the folder containing `clock.py` and run:

```text
python clock.py
```

To check that your Python installation has working Tkinter support, run `python -m tkinter`. A small test window should open.

## Controls

- **Move** by holding the left mouse button and dragging the center of the pane.
- **Resize** by dragging any edge or corner. The text scales to fit the pane, which has a minimum size of 100 × 44 pixels.
- **Change colors** by left-clicking the pane. It starts with bright green text on black. Clicks cycle through dark blue, orange, yellow, green, blue, indigo, and violet backgrounds.
- **Close** by pressing `Esc` while the clock window is active.
