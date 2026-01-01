# import tkinter as tk
# import pygame
# import time
# import re

# # ---------- LRC PARSER ----------
# def parse_lrc(filename):
#     times = []
#     lyrics = []

#     with open(filename, "r", encoding="utf-8") as file:
#         for line in file:
#             matches = re.findall(r"\[(\d+):(\d+\.\d+)\](.*)", line)
#             for m in matches:
#                 minutes = int(m[0])
#                 seconds = float(m[1])
#                 lyric = m[2].strip()

#                 times.append(minutes * 60 + seconds)
#                 lyrics.append(lyric)

#     return times, lyrics


# # ---------- KARAOKE APP ----------
# class KaraokeApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("🎤 DA' Player")

#         pygame.mixer.init()

#         self.times = []
#         self.lyrics = []
#         self.index = 0
#         self.playing = False
#         self.start_time = 0

#         # Button frame
#         btn_frame = tk.Frame(root)
#         btn_frame.pack(pady=10)

#         self.play_btn = tk.Button(btn_frame, text="▶ Play", font=("Arial", 14), 
#                                    command=self.play, width=10)
#         self.play_btn.pack(side=tk.LEFT, padx=5)

#         self.stop_btn = tk.Button(btn_frame, text="⏹ Stop", font=("Arial", 14), 
#                                    command=self.stop, width=10, state=tk.DISABLED)
#         self.stop_btn.pack(side=tk.LEFT, padx=5)

#         # Lyrics display
#         self.text = tk.Text(root, height=20, width=100, font=("Arial", 16), 
#                            bg="black", fg="white")
#         self.text.pack(padx=10, pady=10)
#         self.text.config(state=tk.DISABLED)

#         # Text styles - much more visible colors
#         self.text.tag_config("current", foreground="yellow", font=("Arial", 18, "bold"))
#         self.text.tag_config("past", foreground="gray")
#         self.text.tag_config("future", foreground="white")
#         self.text.tag_config("centered", justify='center')

#         self.text.tag_config("current", foreground="yellow", font=("Arial", 18, "bold"), justify='center')
#         self.text.tag_config("past", foreground="gray", justify='center')
#         self.text.tag_config("future", foreground="white", justify='center')

    
#     def play(self):
#         # Load files
#         self.times, self.lyrics = parse_lrc("/Users/ramiro_ulunque/Documents/Chumu/Robo/karaoke/Ojitos-Lindos.lrc")

#         print("\n" + "="*50)
#         print("🎤 KARAOKE STARTED")
#         print("="*50)
#         print(f"Total lyrics: {len(self.lyrics)}\n")

#         # Clear and populate lyrics
#         self.text.config(state=tk.NORMAL)
#         self.text.delete("1.0", tk.END)

#         for line in self.lyrics:
#             self.text.insert(tk.END, line + "\n", "future")

#         self.text.config(state=tk.DISABLED)

#         # Start music
#         pygame.mixer.music.load("/Users/ramiro_ulunque/Documents/Chumu/Robo/karaoke/Ojitos-Lindos.mp3")
#         pygame.mixer.music.play()

#         # Update UI
#         self.play_btn.config(state=tk.DISABLED)
#         self.stop_btn.config(state=tk.NORMAL)

#         # Start timing
#         self.start_time = time.time()
#         self.index = 0
#         self.playing = True

#         # Start update loop using Tkinter's after (not threading!)
#         self.update_lyrics()

#     def stop(self):
#         # Stop music
#         pygame.mixer.music.stop()
#         self.playing = False

#         print("\n" + "="*50)
#         print("⏹ KARAOKE STOPPED")
#         print("="*50 + "\n")

#         # Clear lyrics
#         self.text.config(state=tk.NORMAL)
#         self.text.delete("1.0", tk.END)
#         self.text.config(state=tk.DISABLED)

#         # Reset UI
#         self.play_btn.config(state=tk.NORMAL)
#         self.stop_btn.config(state=tk.DISABLED)
#         self.index = 0

#     def highlight_line(self, idx):
#         # PRINT THE LYRIC TO TERMINAL
#         print(f"♪ {self.lyrics[idx]}")
        
#         self.text.config(state=tk.NORMAL)
#         self.text.tag_remove("current", "1.0", tk.END)
#         self.text.tag_remove("past", "1.0", tk.END)

#         # Mark past lines as gray
#         for i in range(idx):
#             self.text.tag_add("past", f"{i+1}.0", f"{i+1}.end")

#         # Highlight current line in yellow/bold
#         self.text.tag_add("current", f"{idx+1}.0", f"{idx+1}.end")

#         # Auto-scroll to keep current line visible
#         self.text.see(f"{idx+1}.0")

#         self.text.config(state=tk.DISABLED)
#         self.text.update()  # Force render
#         self.root.update()  # Update window

#     def update_lyrics(self):
           
#             if not self.playing or self.index >= len(self.times):
#                 # Song finished
#                 if self.playing:
#                     self.stop()
#                 return

#             current_time = time.time() - self.start_time

#             if current_time >= self.times[self.index]:
#                 self.highlight_line(self.index)
#                 self.index += 1

#             # Schedule next update in 50ms
#             self.root.after(50, self.update_lyrics)


# # ---------- RUN ----------
# if __name__ == "__main__":
#     root = tk.Tk()
#     app = KaraokeApp(root)
#     root.mainloop()

import tkinter as tk
from tkinter import ttk
import pygame
import time
import re
import os

# ---------- LRC PARSER ----------
def parse_lrc(filename):
    times = []
    lyrics = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            matches = re.findall(r"\[(\d+):(\d+\.\d+)\](.*)", line)
            for m in matches:
                minutes = int(m[0])
                seconds = float(m[1])
                lyric = m[2].strip()

                times.append(minutes * 60 + seconds)
                lyrics.append(lyric)

    return times, lyrics


# ---------- KARAOKE APP ----------
class KaraokeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎤 Karaoke Player")

        pygame.mixer.init()

        self.times = []
        self.lyrics = []
        self.index = 0
        self.playing = False
        self.start_time = 0
        
        # Song directory
        self.song_dir = "/Users/ramiro_ulunque/Documents/Chumu/Robo/karaoke"
        self.songs = self.load_songs()
        self.current_song = None

        # === SONG SELECTION DROPDOWN ===
        select_frame = tk.Frame(root)
        select_frame.pack(pady=10, padx=10, fill=tk.X)
        
        tk.Label(select_frame, text="Select Song:", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
        
        self.song_var = tk.StringVar()
        self.song_dropdown = ttk.Combobox(select_frame, textvariable=self.song_var, 
                                          values=list(self.songs.keys()), 
                                          font=("Arial", 11), width=40, state="readonly")
        self.song_dropdown.pack(side=tk.LEFT, padx=5)
        if self.songs:
            self.song_dropdown.current(0)  # Select first song by default

        # === CONTROL BUTTONS ===
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        self.play_btn = tk.Button(btn_frame, text="▶ Play", font=("Arial", 14), 
                                   command=self.play, width=10)
        self.play_btn.pack(side=tk.LEFT, padx=5)

        self.stop_btn = tk.Button(btn_frame, text="⏹ Stop", font=("Arial", 14), 
                                   command=self.stop, width=10, state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=5)

        # Lyrics display
        self.text = tk.Text(root, height=15, width=70, font=("Arial", 16), 
                           bg="black", fg="white")
        self.text.pack(padx=10, pady=10)
        self.text.config(state=tk.DISABLED)

        # Text styles - much more visible colors
        self.text.tag_config("current", foreground="yellow", font=("Arial", 18, "bold"))
        self.text.tag_config("past", foreground="gray")
        self.text.tag_config("future", foreground="white")
        
        self.text.tag_config("current", foreground="yellow", font=("Arial", 18, "bold"), justify='center')
        self.text.tag_config("past", foreground="gray", justify='center')
        self.text.tag_config("future", foreground="white", justify='center')

    def load_songs(self):
        """Scan directory for MP3 files and matching LRC files"""
        songs = {}
        try:
            for file in os.listdir(self.song_dir):
                if file.endswith(".mp3"):
                    mp3_path = os.path.join(self.song_dir, file)
                    lrc_path = mp3_path.replace(".mp3", ".lrc")
                    
                    # Only add if LRC exists
                    if os.path.exists(lrc_path):
                        song_name = file.replace(".mp3", "")
                        songs[song_name] = {"mp3": mp3_path, "lrc": lrc_path}
        except Exception as e:
            print(f"Error loading songs: {e}")
        
        return songs

    def play(self):
        selected = self.song_var.get()
        if not selected or selected not in self.songs:
            print("No song selected!")
            return
        
        self.current_song = self.songs[selected]
        
        # Load files
        self.times, self.lyrics = parse_lrc(self.current_song["lrc"])

        print("\n" + "="*50)
        print(f"🎤 NOW PLAYING: {selected}")
        print("="*50)
        print(f"Total lyrics: {len(self.lyrics)}\n")

        # Clear and populate lyrics
        self.text.config(state=tk.NORMAL)
        self.text.delete("1.0", tk.END)
        self.text.update()  # Force update

        for line in self.lyrics:
            self.text.insert(tk.END, line + "\n", "future")
        
        self.text.update()  # Force update after inserting
        self.root.update()  # Update entire window
        self.text.config(state=tk.DISABLED)

        # Start music
        pygame.mixer.music.load(self.current_song["mp3"])
        pygame.mixer.music.play()

        # Update UI
        self.play_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.song_dropdown.config(state=tk.DISABLED)  # Disable dropdown while playing

        # Start timing
        self.start_time = time.time()
        self.index = 0
        self.playing = True

        # Start update loop using Tkinter's after (not threading!)
        self.update_lyrics()

    def stop(self):
        # Stop music
        pygame.mixer.music.stop()
        self.playing = False

        print("\n" + "="*50)
        print("⏹ KARAOKE STOPPED")
        print("="*50 + "\n")

        # Clear lyrics
        self.text.config(state=tk.NORMAL)
        self.text.delete("1.0", tk.END)
        self.text.config(state=tk.DISABLED)

        # Reset UI
        self.play_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.song_dropdown.config(state="readonly")  # Re-enable dropdown
        self.index = 0

    def update_lyrics(self):
        if not self.playing or self.index >= len(self.times):
            # Song finished
            if self.playing:
                self.stop()
            return

        current_time = time.time() - self.start_time

        if current_time >= self.times[self.index]:
            self.highlight_line(self.index)
            self.index += 1

        # Schedule next update in 50ms
        self.root.after(50, self.update_lyrics)

    def highlight_line(self, idx):
        # PRINT THE LYRIC TO TERMINAL
        print(f"♪ {self.lyrics[idx]}")
        
        self.text.config(state=tk.NORMAL)
        self.text.tag_remove("current", "1.0", tk.END)
        self.text.tag_remove("past", "1.0", tk.END)

        # Mark past lines as gray
        for i in range(idx):
            self.text.tag_add("past", f"{i+1}.0", f"{i+1}.end")

        # Highlight current line in yellow/bold
        self.text.tag_add("current", f"{idx+1}.0", f"{idx+1}.end")

        # Auto-scroll to keep current line visible
        self.text.see(f"{idx+1}.0")

        self.text.config(state=tk.DISABLED)
        self.text.update()  # Force render
        self.root.update()  # Update window


# ---------- RUN ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = KaraokeApp(root)
    root.mainloop()




