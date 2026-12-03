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

### Step 1: Starting Chat Row & Scrolling (`CHAT_LIST` & `SCROLL_STEP`)
Hover over a chat row in the left sidebar (`CHAT_LIST_X, CHAT_LIST_Y`). This exact spot is clicked to **open each chat** at the start of the loop, and the mouse returns here at the end of the cycle to **scroll down** (`SCROLL_STEP = -72` pixels) to the next conversation:

<img width="806" height="520" alt="image" src="https://github.com/user-attachments/assets/b4f9fe8a-99d0-4297-97d6-775d5fca0c28" />




### Step 2: Chat Three-Dots Menu (`MENU_BTN`)
Hover over the three-dots menu icon `⋮` inside the top-right header of the opened chat (`MENU_BTN_X, MENU_BTN_Y`):


<img width="664" height="585" alt="image" src="https://github.com/user-attachments/assets/e4972cde-e176-4c5a-bc01-20dfcd610657" />


### Step 3: Dropdown Menu Detection & "Export Chat" (`FIRST_ITEM` & `EXPORT_CHAT`)
Open the three-dots menu on an unsaved number (`+...`). The script checks the first item (*"Add to contacts"*) and clicks **"Export chat"** (`EXPORT_CHAT_X, EXPORT_CHAT_Y`):

<img width="1026" height="585" alt="image" src="https://github.com/user-attachments/assets/8cf3fb15-cacf-45b1-b99b-fd8d350e4cf4" />


### Step 4: Export Confirmation Modal (`CONFIRM_EXP`)
Record the coordinates of the black **"Export"** button in the center popup (`CONFIRM_EXP_X, CONFIRM_EXP_Y`):

<img width="870" height="547" alt="image" src="https://github.com/user-attachments/assets/667ca11d-91ad-4a5b-aa6c-43bc61c5771b" />


### Step 5: Windows Save Dialog (`WIN_SAVE`)
Record the coordinates of the **"Save"** button in the Windows file dialog (`WIN_SAVE_X, WIN_SAVE_Y`):

<img width="973" height="683" alt="image" src="https://github.com/user-attachments/assets/33e77bd3-cdc4-49ca-af6f-8f299c0e2eac" />



## 🚀 Running the Exporter

1. Start in **Manual Mode** (`Space` / `Enter`) for 1–2 rows to watch the cursor move to each target and verify alignment before clicking.
2. Once verified, tick **`⚡ AUTOMATIC Mode`** to let it export all remaining customer chats to your `Downloads` folder.
3. To stop immediately at any time, move the mouse quickly to the top-left corner (`0, 0`).

## 📄 License

MIT License — free to use, modify, and share.

## 👤 Author

Created by **CostyCNC** — DIY CNC Hot Wire Foam Cutters, Electronics & Open-Source Tools.
- Website: [costycnc.it](https://costycnc.it)
- YouTube: [youtube](https://www.youtube.com/@bobyca2003)
- GitHub: ([https://github.com](https://github.com/costycnc?tab=repositories)

