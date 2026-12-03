import time
import tkinter as tk
import pyautogui

# --- SCREEN COORDINATES (Adjust using the live mouse tracker in the top bar) ---
MENU_BTN_X,     MENU_BTN_Y     = 1876, 190   # 1. Three dots menu icon (top-right inside chat)
FIRST_ITEM_X,   FIRST_ITEM_Y   = 1750, 238   # 2. First menu item ("Add to contacts" vs "Contact info")
EXPORT_CHAT_X,  EXPORT_CHAT_Y  = 1746, 615   # 3. "Export chat" menu item
CONFIRM_EXP_X,  CONFIRM_EXP_Y  = 1173, 757   # 4. "Export" confirmation button in modal
WIN_SAVE_X,     WIN_SAVE_Y     = 1220, 746   # 5. Windows "Save" dialog button
CHAT_LIST_X,    CHAT_LIST_Y    = 250,  635   # 6. Chat row in the left sidebar

CHATS_TO_SCAN = 40
SCROLL_STEP = -72  # Pixels to scroll down per chat row


def is_unsaved_contact():
    """
    Detects if the opened chat belongs to an unsaved phone number (+...).
    For unsaved numbers, the first dropdown item is 'Add to contacts' (longer text),
    whereas for saved contacts it is 'Contact info' (shorter text).
    """
    img = pyautogui.screenshot(region=(1785, FIRST_ITEM_Y - 8, 50, 16))
    dark_pixels = 0
    for x in range(50):
        for y in range(16):
            r, g, b = img.getpixel((x, y))
            if r < 150 and g < 150 and b < 150:
                dark_pixels += 1
    return dark_pixels > 8


# --- ALWAYS-ON-TOP CONTROL WINDOW ---
root = tk.Tk()
root.title("WhatsApp Web Exporter - Control & Coordinates")
root.attributes("-topmost", True)
root.geometry("490x240+60+60")

lbl_mouse = tk.Label(
    root, text="Mouse -> X: 0   Y: 0",
    font=("Arial", 12, "bold"), bg="#eef2f5", fg="#333333", pady=4
)
lbl_mouse.pack(fill="x")

lbl_title = tk.Label(root, text="Ready to start", font=("Arial", 11, "bold"), fg="#1a73e8")
lbl_title.pack(pady=(8, 2))

lbl_action = tk.Label(root, text="", font=("Arial", 11), wraplength=460, justify="center")
lbl_action.pack(pady=6)

proceed_var = tk.BooleanVar(value=False)
auto_mode = tk.BooleanVar(value=False)


def on_continue(event=None):
    proceed_var.set(True)


def on_toggle_mode():
    if auto_mode.get():
        btn_ok.config(text="⚡ AUTOMATIC MODE ACTIVE", bg="#fff3cd")
        proceed_var.set(True)
    else:
        btn_ok.config(text="▶ CLICK & CONTINUE (Space / Enter)", bg="#d4edda")


chk_auto = tk.Checkbutton(
    root,
    text="⚡ AUTOMATIC Mode (run continuously without pausing)",
    variable=auto_mode,
    command=on_toggle_mode,
    font=("Arial", 10, "bold"),
    fg="#d9534f"
)
chk_auto.pack(pady=4)

btn_ok = tk.Button(
    root,
    text="▶ CLICK & CONTINUE (Space / Enter)",
    font=("Arial", 11, "bold"),
    bg="#d4edda",
    width=34,
    command=on_continue
)
btn_ok.pack(pady=6)

root.bind("<space>", on_continue)
root.bind("<Return>", on_continue)


def update_mouse_coords():
    try:
        x, y = pyautogui.position()
        lbl_mouse.config(text=f"Mouse -> X: {x}   Y: {y}")
        root.after(100, update_mouse_coords)
    except Exception:
        pass


update_mouse_coords()


def wait_for_user(title, description, auto_delay=0.6):
    lbl_title.config(text=title)
    lbl_action.config(text=description)
    root.attributes("-topmost", True)
    root.update()
    if auto_mode.get():
        time.sleep(auto_delay)
    else:
        proceed_var.set(False)
        root.lift()
        root.focus_force()
        root.wait_variable(proceed_var)


def move_and_confirm(title, x, y, description, auto_delay=0.6):
    """Moves cursor to target coordinates first so you can visually verify before clicking."""
    pyautogui.moveTo(x, y, duration=0.4)
    wait_for_user(title, description, auto_delay)


wait_for_user(
    "START",
    "Place WhatsApp Web behind this window.\n"
    "Use Step-by-Step mode to verify coordinates, then check AUTOMATIC.\n"
    "(Emergency stop: slam the mouse to top-left corner 0,0)"
)

for i in range(CHATS_TO_SCAN):
    row_info = f"ROW {i + 1} of {CHATS_TO_SCAN}"

    # STEP 1: Select chat in left sidebar
    move_and_confirm(row_info, CHAT_LIST_X, CHAT_LIST_Y, f"STEP 1: Select chat ({CHAT_LIST_X}, {CHAT_LIST_Y}).", 0.4)
    pyautogui.click()
    time.sleep(0.6)

    # STEP 2: Open chat three-dots menu
    move_and_confirm(row_info, MENU_BTN_X, MENU_BTN_Y, f"STEP 2: Open menu ({MENU_BTN_X}, {MENU_BTN_Y}).", 0.4)
    pyautogui.click()
    time.sleep(0.7)

    # Check if contact is an unsaved number (+...)
    if is_unsaved_contact():
        # STEP 3: Click "Export chat"
        move_and_confirm(row_info, EXPORT_CHAT_X, EXPORT_CHAT_Y, f"Unsaved number detected! Click 'Export chat' ({EXPORT_CHAT_X}, {EXPORT_CHAT_Y}).", 0.4)
        pyautogui.click()
        time.sleep(0.8)

        # STEP 4: Click "Export" confirmation button
        move_and_confirm(row_info, CONFIRM_EXP_X, CONFIRM_EXP_Y, f"STEP 4: Confirm 'Export' ({CONFIRM_EXP_X}, {CONFIRM_EXP_Y}).", 0.5)
        pyautogui.click()
        time.sleep(1.5)

        # STEP 5: Click Windows "Save" button
        move_and_confirm(row_info, WIN_SAVE_X, WIN_SAVE_Y, f"STEP 5: Click 'Save' ({WIN_SAVE_X}, {WIN_SAVE_Y}).", 0.5)
        pyautogui.click()
        time.sleep(1.0)
    else:
        # Close menu and skip saved contact
        move_and_confirm(row_info, MENU_BTN_X, MENU_BTN_Y, "Saved contact ('Contact info'). Close menu and skip.", 0.3)
        pyautogui.click()
        time.sleep(0.4)

    # FINAL STEP: Scroll down to next chat row
    move_and_confirm(row_info, CHAT_LIST_X, CHAT_LIST_Y, f"FINAL STEP: Scroll to next chat ({SCROLL_STEP}px).", 0.3)
    pyautogui.scroll(SCROLL_STEP)
    time.sleep(0.5)

root.destroy()
print("Done!")
