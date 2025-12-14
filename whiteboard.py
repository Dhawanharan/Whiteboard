import tkinter as tk                 # Standard Tkinter alias
from tkinter import ttk              # Used for the themed widgets
from ttkbootstrap import Style       # Import the styling engine

# --- Whiteboard Application Class ---
class Whiteboard:
    def __init__(self, master):
        self.master = master
        self.master.title("Interactive Whiteboard")
        self.master.resizable(False, False)
        
        # 1. Setup the ttkbootstrap style (using the 'pulse' theme)
        self.style = Style(theme="pulse")
        
        # 2. Create the main drawing canvas
        self.canvas = tk.Canvas(self.master, width=1200, height=600, bg="white")
        self.canvas.pack()
        
        # 3. Create a frame for the control buttons
        self.button_frame = ttk.Frame(self.master)
        self.button_frame.pack(side="top", pady=10)
        
        # 4. Define button configurations: Text, ttkbootstrap Style, and Command
        button_config ={
            # Color buttons to change the drawing color
            "black": ("dark.TButton", lambda: self.change_color("black")),
            "red": ("danger.TButton", lambda: self.change_color("red")),
            "green": ("success.TButton", lambda: self.change_color("green")),
            # Control button to clear the canvas
            "clear": ("light.TButton", self.clear_canvas)
        }
        
        # 5. Create and pack the buttons
        for color, (style, command) in button_config.items():
            ttk.Button(self.button_frame, 
                       text=color.capitalize(), 
                       style=style, 
                       command=command).pack(side="left", padx=5, pady=5)
            
        # 6. Initialize drawing state variables
        self.draw_color = "black"  # Default drawing color
        self.line_width = 5        # Thickness of the line
        self.old_x, self.old_y = None, None # Stores the previous mouse position for drawing segments
        
        # 7. Bind mouse events to drawing methods
        # <Button-1>: Left mouse button click (starts a new line)
        self.canvas.bind("<Button-1>", self.start_line)
        # <B1-Motion>: Left mouse button held down and moved (draws line segments)
        self.canvas.bind("<B1-Motion>", self.draw_line)
    
    # --- Event Handler Methods ---
    
    def start_line(self, event):
        """Records the initial mouse position when the user clicks."""
        # Sets the starting point for the first line segment
        self.old_x, self.old_y = event.x, event.y
        
    def draw_line(self, event):
        """Draws a line segment between the previous point and the current mouse position."""
        # Ensure we have a previous point recorded (i.e., we are actively drawing)
        if self.old_x is not None and self.old_y is not None:
            self.canvas.create_line(self.old_x, self.old_y, event.x, event.y,
                                     width=self.line_width, 
                                     fill=self.draw_color,
                                     capstyle=tk.ROUND,      # Makes line ends round
                                     smooth=tk.TRUE)         # Ensures smooth curves
            
            # Update the previous coordinates to the current coordinates for the next segment
            self.old_x, self.old_y = event.x, event.y
    
    def change_color(self, new_color):
        """Changes the current drawing color."""
        self.draw_color = new_color
        
    def clear_canvas(self):
        """Deletes all items (drawings) currently on the canvas."""
        self.canvas.delete("all") 

# --- Main Application Loop ---
if __name__ == "__main__":
    # Create the main window instance
    root = tk.Tk()
    # Initialize the Whiteboard application
    whiteboard = Whiteboard(root)
    # Start the Tkinter event loop (required for the GUI to display and run)
    root.mainloop()