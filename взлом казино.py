import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import font as tkfont
from tkinter import ttk


TITLE = "Взлом КАЗИНО"
START_PERCENT = 14
START_AMOUNT = 12_050
TOTAL_AMOUNT = 70_055_020
VIDEO_URL = "https://www.youtube.com/watch?v=vTUP8eimDuY"


def _button_style(style, name, images, font, foreground):
    normal, hover, pressed, focused = images
    element = f"{name}.background"
    style.element_create(
        element, "image", normal, ("pressed", pressed), ("focus", focused), ("active", hover)
    )
    layout = [(element, {"sticky": "nswe", "children": [("Button.label", {"sticky": "nswe"})]})]
    style.layout(f"{name}.TButton", layout)
    style.configure(f"{name}.TButton", font=font, foreground=foreground)
    style.map(f"{name}.TButton", foreground=[("disabled", "#6e7478")])


def build_dialog(window: tk.Tk) -> None:
    width, height = 360, 148
    window.withdraw()
    window.overrideredirect(True)
    window.resizable(False, False)
    window.title(TITLE)
    x = (window.winfo_screenwidth() - width) // 2
    y = (window.winfo_screenheight() - height) // 2
    window.geometry(f"{width}x{height}+{x}+{y}")

    family = "Segoe UI" if "Segoe UI" in tkfont.families(window) else "Arial"
    font = (family, -12)
    bold = (family, -12, "bold")
    canvas = tk.Canvas(window, width=width, height=height, bg="#b6d7e9", bd=0, highlightthickness=0)
    canvas.pack()
    art = tk.PhotoImage(master=canvas, file=str(Path(__file__).with_name("basic.png")))
    canvas.images = []

    def tile(x, y, width, height):
        image = tk.PhotoImage(master=canvas)
        image.tk.call(image, "copy", art, "-from", x, y, x + width, y + height)
        canvas.images.append(image)
        return image

    canvas.create_image(1, 1, anchor="nw", image=tile(0, 0, 358, 29), tags="titlebar")
    canvas.create_rectangle(0, 0, width - 1, height - 1, outline="#94b2c4")
    canvas.create_rectangle(3, 30, width - 4, height - 4, fill="white", outline="#b1cbd9")

    canvas.create_image(8, 15, anchor="w", image=tile(248, 47, 32, 17), tags="titlebar")
    canvas.create_text(45, 15, text=TITLE, anchor="w", font=font, fill="#15222e", tags="titlebar")
    if window.tk.call("tk", "windowingsystem") == "win32":
        window.iconbitmap(str(Path(__file__).with_name("777.ico")))

    def grab_title(event):
        nonlocal drag_offset
        drag_offset = (event.x_root - window.winfo_x(), event.y_root - window.winfo_y())

    def move_window(event):
        drag_x, drag_y = drag_offset
        window.geometry(f"+{event.x_root - drag_x}+{event.y_root - drag_y}")

    drag_offset = (0, 0)
    canvas.tag_bind("titlebar", "<ButtonPress-1>", grab_title)
    canvas.tag_bind("titlebar", "<B1-Motion>", move_window)

    def text_line(y, *parts):
        line = tk.Frame(canvas, bg="white")
        for index, part in enumerate(parts):
            content = {"textvariable": part} if isinstance(part, tk.StringVar) else {"text": part}
            tk.Label(
                line, bg="white", fg="#111111", font=bold if index % 2 else font,
                padx=0, pady=0, bd=0, **content,
            ).pack(side="left")
        canvas.create_window(width // 2, y, window=line)

    percent_text = tk.StringVar(window)
    amount_text = tk.StringVar(window)
    text_line(44, "Казино взломано на ", percent_text)
    text_line(61, "Выкачано ", amount_text, " руб. из ", f"{TOTAL_AMOUNT:,}".replace(",", " "), " руб.")
    text_line(80, "Продолжить?")

    canvas.create_rectangle(87, 95, 272, 105, outline="#b2b4b6")
    canvas.create_image(88, 96, anchor="nw", image=tile(0, 29, 184, 9))
    progress = tk.PhotoImage(master=canvas)
    canvas.create_image(88, 96, anchor="nw", image=progress)

    def show_progress(percent):
        percent_text.set(f"{percent}%.")
        amount = START_AMOUNT + (TOTAL_AMOUNT - START_AMOUNT) * (percent - START_PERCENT) // (100 - START_PERCENT)
        amount_text.set(f"{amount:,}".replace(",", " "))
        filled_width = 184 * percent // 100
        progress.tk.call(progress, "copy", art, "-from", 0, 38, filled_width, 47)

    pending = None

    def close(_event=None):
        if pending is not None:
            window.after_cancel(pending)
        window.destroy()

    def advance(percent):
        nonlocal pending
        show_progress(percent)
        if percent < 100:
            pending = window.after(25, advance, percent + 1)
        else:
            pending = None
            percent_text.set("159 УК РФ%")
            webbrowser.open(VIDEO_URL)

    def start():
        yes.state(["disabled"])
        no.focus_set()
        advance(START_PERCENT + 1)

    style = ttk.Style(window)
    style.theme_use("clam")
    button_faces = [tile(index * 62, 47, 62, 20) for index in range(4)]
    close_faces = [tile(index * 22, 67, 22, 14) for index in range(4)]
    _button_style(style, "Basic", button_faces, font, "#151515")
    _button_style(style, "Caption", close_faces, bold, "white")
    take_focus = window.register(lambda path: window.nametowidget(path).instate(["!disabled"]))
    yes = ttk.Button(canvas, name="yes", text="Да", command=start, style="Basic.TButton", takefocus=take_focus)
    no = ttk.Button(canvas, name="no", text="Нет", command=close, style="Basic.TButton", takefocus=take_focus)
    dismiss = ttk.Button(canvas, name="close", text="×", command=close, style="Caption.TButton", takefocus=False)
    canvas.create_window(130, 126, window=yes, width=62, height=20)
    canvas.create_window(231, 126, window=no, width=62, height=20)
    canvas.create_window(340, 14, window=dismiss, width=22, height=14)

    def enter(_event):
        focused = window.focus_get()
        (yes if focused is yes else no).invoke()
        return "break"

    window.bind("<Return>", enter)
    window.bind("<KP_Enter>", enter)
    window.bind("<Escape>", close)
    window.bind("<Alt-F4>", close)
    window.protocol("WM_DELETE_WINDOW", close)
    show_progress(START_PERCENT)
    window.deiconify()
    window.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    build_dialog(root)
    root.mainloop()
