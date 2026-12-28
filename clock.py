"""
This moveable resizable clock was generated in VS Code by Codex GPT-6.2 Sol with Medium reasoning effort.
The prompt was to generate this code given the Clock.java file that was created first.
"""

import tkinter as tk
from datetime import datetime
from tkinter import font


WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
# Use a full-length date and time to size the fixed-width display.
WIDEST_DISPLAY = "00:00:00  Wed 12/31"
PAD_X, PAD_Y = 18, 12
MIN_WIDTH, MIN_HEIGHT = 100, 44
RESIZE_MARGIN = 8
COLORS = (
    ("#000000", "#00ff00"),  # Black
    ("#000080", "#ffffff"),  # Dark blue
    ("#ff9200", "#000000"),  # Orange
    ("#ffd600", "#000000"),  # Yellow
    ("#2ea043", "#000000"),  # Green
    ("#2155cd", "#ffffff"),  # Blue
    ("#4b0082", "#ffffff"),  # Indigo
    ("#8425ac", "#ffffff"),  # Violet
)
CURSORS = (
    ("top_left_corner", "top_side", "top_right_corner"),
    ("left_side", "fleur", "right_side"),
    ("bottom_left_corner", "bottom_side", "bottom_right_corner"),
)


def resize_direction(position, length):
    # Return -1 for the leading edge, 0 for the interior, or 1 for the trailing edge.
    if position < RESIZE_MARGIN:
        return -1
    return int(position >= length - RESIZE_MARGIN)


class Clock:
    def __init__(self, window):
        self.window = window
        window.title("Digital Clock")
        # Remove the window frame so the display itself handles moving and resizing.
        window.overrideredirect(True)
        window.minsize(MIN_WIDTH, MIN_HEIGHT)

        self.clock_font = font.nametofont("TkFixedFont", root=window).copy()
        # Negative Tk font sizes are measured in pixels, like the window dimensions.
        self.clock_font.configure(size=-16, weight="bold")
        self.measure_font = self.clock_font.copy()
        self.display = tk.Label(
            window, font=self.clock_font, padx=PAD_X, pady=PAD_Y,
            borderwidth=0, highlightthickness=0,
        )
        self.display.pack(fill="both", expand=True)

        # Size the window for the display and center it on the screen.
        width = max(MIN_WIDTH, self.clock_font.measure(WIDEST_DISPLAY) + 2 * PAD_X)
        height = max(MIN_HEIGHT, self.clock_font.metrics("linespace") + 2 * PAD_Y)
        x = (window.winfo_screenwidth() - width) // 2
        y = (window.winfo_screenheight() - height) // 2
        window.geometry(f"{width}x{height}+{x}+{y}")

        self.color_index = 0
        self.apply_colors()
        self.drag_origin = None
        self.dragged = False
        self.display.bind("<Configure>", self.fit_font)
        self.display.bind("<Motion>", self.update_cursor)
        self.display.bind("<ButtonPress-1>", self.start_drag)
        self.display.bind("<B1-Motion>", self.drag)
        self.display.bind("<ButtonRelease-1>", self.end_drag)
        window.bind("<Escape>", lambda event: window.destroy())
        self.update_time()

    def update_time(self):
        now = datetime.now()
        self.display.configure(
            text=f"{now:%H:%M:%S}  {WEEKDAYS[now.weekday()]} {now.month}/{now.day}"
        )
        # Schedule the next refresh through Tk's event loop.
        self.window.after(200, self.update_time)

    def apply_colors(self):
        background, foreground = COLORS[self.color_index]
        self.display.configure(background=background, foreground=foreground)

    def fit_font(self, event):
        width = event.width - 2 * PAD_X
        height = event.height - 2 * PAD_Y
        # Binary-search for the largest font that fits, using a copy to measure each size.
        smallest, largest = 1, max(1, height)
        while smallest < largest:
            size = (smallest + largest + 1) // 2
            self.measure_font.configure(size=-size)
            if (self.measure_font.measure(WIDEST_DISPLAY) <= width
                    and self.measure_font.metrics("linespace") <= height):
                smallest = size
            else:
                largest = size - 1
        if self.clock_font.cget("size") != -smallest:
            self.clock_font.configure(size=-smallest)

    def edges_at(self, event):
        return (
            resize_direction(event.x, self.display.winfo_width()),
            resize_direction(event.y, self.display.winfo_height()),
        )

    def update_cursor(self, event):
        horizontal, vertical = self.edges_at(event)
        self.display.configure(cursor=CURSORS[vertical + 1][horizontal + 1])

    def start_drag(self, event):
        # Capture screen coordinates and window bounds at the start of the gesture.
        self.drag_origin = event.x_root, event.y_root
        self.dragged = False
        self.drag_edges = self.edges_at(event)
        self.start_bounds = (
            self.window.winfo_x(), self.window.winfo_y(),
            self.window.winfo_width(), self.window.winfo_height(),
        )

    def drag(self, event):
        if self.drag_origin is None:
            return
        dx = event.x_root - self.drag_origin[0]
        dy = event.y_root - self.drag_origin[1]
        self.dragged = self.dragged or dx != 0 or dy != 0
        x, y, width, height = self.start_bounds
        horizontal, vertical = self.drag_edges
        # Dragging from the interior moves the window. Edges and corners resize it.
        if horizontal == 0 and vertical == 0:
            self.window.geometry(f"+{x + dx}+{y + dy}")
            return

        new_width = max(MIN_WIDTH, width + horizontal * dx)
        new_height = max(MIN_HEIGHT, height + vertical * dy)
        # Keep the opposite edge fixed when resizing from the left or top.
        if horizontal < 0:
            x += width - new_width
        if vertical < 0:
            y += height - new_height
        self.window.geometry(f"{new_width}x{new_height}+{x}+{y}")

    def end_drag(self, event):
        # A click without pointer movement advances to the next color pair.
        if self.drag_origin is not None and not self.dragged:
            self.color_index = (self.color_index + 1) % len(COLORS)
            self.apply_colors()
        self.drag_origin = None
        self.update_cursor(event)


if __name__ == "__main__":
    root = tk.Tk()
    Clock(root)
    root.mainloop()
