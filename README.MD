# ✍️ Interactive Whiteboard Application

A simple, aesthetically pleasing whiteboard drawing application built with Python, Tkinter, and the modern styling library `ttkbootstrap`.

## ✨ Features

  * **Customizable Canvas:** A large 1200x800 pixel drawing area with a white background.
  * **Color Selection:** Easily switch between common drawing colors: **Black**, **Red**, and **Green**.
  * **Smooth Drawing:** Uses `tk.Canvas.create_line` with `smooth=tk.TRUE` and `capstyle=tk.ROUND` for a natural drawing feel.
  * **Clear Functionality:** A button to instantly erase all drawings on the canvas.
  * **Modern Look:** Utilizes `ttkbootstrap` for a professional, themed UI (using the "pulse" theme).

## 🚀 Getting Started

### Prerequisites

This project requires Python and the `ttkbootstrap` library. Tkinter is included with standard Python installations.

1.  **Install `ttkbootstrap`:**

    ```bash
    pip install ttkbootstrap
    ```

### Running the Application

1.  **Save the Code:** Save the Python code above as `whiteboard.py`.

2.  **Open Terminal/Command Prompt:** Navigate to the directory where you saved the file.

3.  **Execute the Script:** Run the application using the Python interpreter:

    ```bash
    python whiteboard.py
    ```

## 🎮 How to Use

1.  Click the color buttons (**Black, Red, Green**) to select your drawing color.
2.  Click and drag the **Left Mouse Button** anywhere on the white canvas to draw.
3.  Click the **Clear** button to wipe the canvas clean.

## ⚙️ Code Overview / Architecture

The application is encapsulated within the `Whiteboard` class.

| Method / Component | Description |
| :--- | :--- |
| **`__init__`** | Sets up the main window, initializes the `ttkbootstrap` style, creates the `tk.Canvas`, and builds the color selection buttons. |
| **`self.canvas.bind`** | Connects the mouse events to the drawing methods: `<Button-1>` (left-click down) triggers `start_line`, and `<B1-Motion>` (left-click held and moved) triggers `draw_line`. |
| **`start_line(event)`** | Records the initial coordinates (`event.x`, `event.y`) to begin a drawing stroke. |
| **`draw_line(event)`** | Continuously draws short line segments from the previous point to the current mouse position, creating the illusion of smooth, continuous freehand drawing. |
| **`change_color(new_color)`** | Updates the `self.draw_color` property. |
| **`clear_canvas()`** | Calls `self.canvas.delete("all")` to remove every drawn item. |

## 📝 Future Improvements

  * Implement line thickness selection (e.g., small, medium, large).
  * Add an **Eraser** tool (drawing with the canvas background color).
  * Add an **"Undo"** feature by tracking drawn objects in a list.
  * Implement saving the drawing as an image file (e.g., PNG).

-----
