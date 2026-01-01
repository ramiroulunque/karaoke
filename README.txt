# 🎤 Karaoke Player

A simple karaoke application that plays songs with synchronized lyrics display.

## 📋 Requirements

### Software Versions
- **Python**: 3.12.x (recommended) or 3.9.6+
- **pygame**: 2.6.1 or higher
- **tkinter**: Included with Python (built-in)

### Operating System
- macOS (tested)
- Should work on Windows and Linux with minor adjustments

## 🔧 Installation

### Step 1: Install Python
1. Download Python 3.12.x from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. Verify installation:
   ```bash
   python3.12 --version
   ```

### Step 2: Install pygame
```bash
python3.12 -m pip install pygame
```

### Step 3: Verify tkinter (should be included)
```bash
python3.12 -c "import tkinter; print('tkinter works!')"
```

## 📁 File Structure

Your karaoke folder should look like this:
```
karaoke/
├── karaoke.py              # Main application
├── Song-Name.mp3           # Audio file
├── Song-Name.lrc           # Lyrics file (same name as MP3)
├── Another-Song.mp3
├── Another-Song.lrc
└── ...
```

**Important**: Each song needs TWO files with matching names:
- `.mp3` file - the audio
- `.lrc` file - the lyrics with timestamps

## 🎵 LRC File Format

LRC files contain timestamped lyrics. Example format:

```
[00:12.00]First line of lyrics
[00:15.50]Second line of lyrics
[00:20.00]Third line of lyrics
[00:25.30]And so on...
```

Format: `[MM:SS.xx]Lyric text`
- `MM` = minutes (2 digits)
- `SS` = seconds (2 digits)
- `xx` = hundredths of seconds (2 digits)

You can find or create LRC files online.

## 🚀 How to Run

### Method 1: Using Python 3.12
```bash
cd /path/to/your/karaoke/folder
python3.12 karaoke.py
```

### Method 2: Using system Python
```bash
cd /path/to/your/karaoke/folder
python3 karaoke.py
```

## 🎮 How to Use

1. **Launch the app** - A window opens with Play and Stop buttons
2. **The app automatically loads** all songs that have matching .mp3 and .lrc files
3. **Click Play** - Music starts and lyrics appear
4. **Watch the lyrics**:
   - **Yellow/Bold** = Current line
   - **Gray** = Past lines
   - **White** = Upcoming lines
5. **Click Stop** - Music and lyrics stop

## ⚙️ Features

- ✅ Automatic song file detection
- ✅ Synchronized lyrics display
- ✅ Color-coded lyrics (past/current/future)
- ✅ Auto-scroll to keep current lyric visible
- ✅ Simple Play/Stop controls
- ✅ Clean, easy-to-read interface

## 🐛 Troubleshooting

### "No module named 'pygame'"
Install pygame:
```bash
python3.12 -m pip install pygame
```

### "command not found: python3"
Use the full path:
```bash
/usr/local/bin/python3.12 karaoke.py
```

### Lyrics don't show in GUI
- Make sure you're using Python 3.12 (not the system Python 3.9)
- Try reinstalling Python from python.org
- On macOS, avoid the system Python - download from python.org

### Music plays but no lyrics
- Check that your .lrc file has the same name as the .mp3 file
- Verify the .lrc file format is correct (see format above)
- Make sure both files are in the same folder as karaoke.py

### "Text widget is deprecated" warning
This is a known macOS issue with older Python versions. Solution: Use Python 3.12+ from python.org

## 📝 Customization

### Change Text Size
In `karaoke.py`, find this line:
```python
self.text = tk.Text(root, height=15, width=70, font=("Arial", 16), ...)
```

Modify:
- `height=15` - Number of visible lines
- `width=70` - Width in characters
- `font=("Arial", 16)` - Font family and size

### Change Colors
Find these lines in `__init__`:
```python
self.text.tag_config("current", foreground="yellow", font=("Arial", 18, "bold"))
self.text.tag_config("past", foreground="gray")
self.text.tag_config("future", foreground="white")
```

Change `foreground` to any color: "red", "blue", "green", "cyan", "magenta", etc.

## 🎯 Tips

- Use high-quality .lrc files for accurate synchronization
- Keep song names simple (avoid special characters)
- Test with one song first before adding many
- If timing is off, you may need to edit the .lrc file timestamps

## 📄 License

This is a personal project - feel free to modify and use as you like!

## 🙋 Support

If you have issues:
1. Check that Python 3.12 is installed
2. Verify pygame is installed
3. Make sure .mp3 and .lrc filenames match exactly
4. Check that .lrc file format is correct

---

**Enjoy your karaoke! 🎤🎵**