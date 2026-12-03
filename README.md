# WhatsApp Web Bulk Chat Exporter (Unsaved Contacts)

A lightweight, zero-bloat Python GUI utility to automate WhatsApp Web's native **"Export chat"** feature across multiple conversations.

Unlike blind macro recorders (such as KeymouseGo or TinyTask) that break whenever a saved contact shifts the menu layout by one row, this script **visually inspects the first dropdown menu item** (*"Add to contacts"* vs *"Contact info"*) to automatically export only unsaved phone numbers (`+...`) and skip personal contacts.

## ✨ Key Features

- **100% Native & Safe:** Works directly on your regular, already-logged-in Google Chrome / Edge browser—no QR code re-login, no headless browser detection, and no third-party extensions reading your messages.
- **Smart Contact Filtering (Menu-Based):** Automatically detects whether a chat belongs to an **unsaved phone number (`+...`)** or a **saved contact** by checking the length of the first dropdown menu item, skipping personal contacts automatically.
- **Visual Step-by-Step + Automatic Modes:**
  - **Manual Mode:** Moves the cursor to the target button *first* and pauses so you can visually verify alignment before clicking (`Space` / `Enter` to proceed).
  - **Automatic Mode:** Check the `⚡ AUTOMATIC Mode` box at any time to let it export dozens of chats hands-free.
- **Built-in Live Coordinate Tracker:** Displays real-time `X, Y` mouse coordinates at the top of the floating window for effortless calibration on any screen resolution.
- **Instant Emergency Stop:** Slam the mouse cursor to the top-left corner of the screen (`0, 0`) at any moment to immediately abort (`PyAutoGUI FailSafe`).

## 🛠️ Requirements

- **OS:** Windows (easily adaptable to macOS/Linux)
- **Python:** 3.8+
- **Dependencies:** Only `pyautogui` (`tkinter` is included with standard Python)

```bash
pip install pyautogui
```

## 📸 Visual Guide & Coordinate Calibration

1. Open **WhatsApp Web** in your browser (maximized) and run:
   ```bash
   python wa_chat_exporter.py
   ```
2. Hover your mouse over the target spots shown below and read the live `Mouse -> X: ... Y: ...` coordinates at the top of the floating window. Update the constants at the top of `wa_chat_exporter.py` if needed.

### Step 1 & 2: Chat Row & Three-Dots Menu (`CHAT_LIST` & `MENU_BTN`)
Hover over a chat row in the left sidebar (`CHAT_LIST_X, CHAT_LIST_Y`) and the three-dots icon `⋮` at the top-right (`MENU_BTN_X, MENU_BTN_Y`):

![Chat List and Menu Coordinates](1.jpg)

### Step 3: Dropdown Menu Detection & "Export Chat" (`FIRST_ITEM` & `EXPORT_CHAT`)
Open the three-dots menu on an unsaved number (`+...`). The script checks the first item (*"Add to contacts"*) and clicks **"Export chat"** (`EXPORT_CHAT_X, EXPORT_CHAT_Y`):

![Dropdown Menu and Export Chat](2.jpg)

### Step 4: Export Confirmation Modal (`CONFIRM_EXP`)
Record the coordinates of the black **"Export"** button in the center popup (`CONFIRM_EXP_X, CONFIRM_EXP_Y`):

![Export Confirmation Button](3.jpg)

### Step 5: Windows Save Dialog (`WIN_SAVE`)
Record the coordinates of the **"Save"** button in the Windows file dialog (`WIN_SAVE_X, WIN_SAVE_Y`):

![Windows Save Dialog](4.jpg)

## 🚀 Running the Exporter

1. Start in **Manual Mode** (`Space` / `Enter`) for 1–2 rows to watch the cursor move to each target and verify alignment before clicking.
2. Once verified, tick **`⚡ AUTOMATIC Mode`** to let it export all remaining customer chats to your `Downloads` folder.
3. To stop immediately at any time, move the mouse quickly to the top-left corner (`0, 0`).

## 📄 License

MIT License — free to use, modify, and share.
