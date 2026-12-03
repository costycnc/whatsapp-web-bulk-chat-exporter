# WhatsApp Web Bulk Chat Exporter (Unsaved Contacts)

A lightweight, zero-bloat Python GUI utility to automate WhatsApp Web's native **"Export chat"** feature across multiple conversations.

Instead of relying on brittle browser automation (which WhatsApp Web actively blocks) or third-party browser extensions that compromise your privacy, this script uses pure OS-level mouse and keyboard simulation (`PyAutoGUI`) paired with an always-on-top `Tkinter` control panel.

## ✨ Key Features

- **100% Native & Safe:** Works directly on your regular, already-logged-in Google Chrome / Edge browser—no QR code re-login, no headless browser detection, and no third-party extensions reading your messages.
- **Smart Contact Filtering (Menu-Based):** Automatically detects whether a chat belongs to an **unsaved phone number (`+...`)** or a **saved contact** by checking the length of the first dropdown menu item (*"Add to contacts"* vs *"Contact info"*), skipping personal contacts automatically.
- **Visual Step-by-Step + Automatic Modes:**
  - **Manual Mode:** Moves the cursor to the target button *first* and pauses so you can visually verify alignment before clicking (`Space` / `Enter` to proceed).
  - **Automatic Mode:** Check the `AUTOMATIC` box at any time to let it export dozens of chats hands-free.
- **Built-in Live Coordinate Tracker:** Displays real-time `X, Y` mouse coordinates at the top of the floating window for effortless calibration on any screen resolution.
- **Instant Emergency Stop:** Slam the mouse cursor to the top-left corner of the screen (`0, 0`) at any moment to immediately abort (`PyAutoGUI FailSafe`).

## 🛠️ Requirements

- **OS:** Windows (easily adaptable to macOS/Linux)
- **Python:** 3.8+
- **Dependencies:** Only `pyautogui` (`tkinter` is included with standard Python)

```bash
pip install pyautogui
```

## 🚀 Usage

1. Open **WhatsApp Web** in your browser (maximized).
2. Run the script:
   ```bash
   python wa_chat_exporter.py
   ```
3. **Calibrate Coordinates (First Run Only):**
   - Hover your mouse over each target button on WhatsApp Web and read the live `X, Y` values shown at the top of the floating control window.
   - Update the 6 coordinate constants at the top of `wa_chat_exporter.py` if your screen resolution or browser zoom differs from `1920x1080` at `100%`.
4. **Run:**
   - Start in **Manual Mode** (`Space` / `Enter`) for 1–2 rows to verify every click lands cleanly.
   - Tick **`⚡ AUTOMATIC Mode`** to let it export all remaining customer chats to your `Downloads` folder.

## ⚠️ Notes

- Designed for WhatsApp Web's native **"Export chat"** menu option (available in recent WhatsApp Web / WhatsApp Business Web builds).
- If your WhatsApp Web interface is in a language other than English/Italian, verify the `region` pixel check inside `is_unsaved_contact()` to match the text length difference between *"Add to contacts"* and *"Contact info"* in your language.

## 📄 License

MIT License — free to use, modify, and share.

