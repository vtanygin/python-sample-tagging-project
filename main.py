import tkinter as tk
from tkinter import filedialog, ttk
import xml.etree.ElementTree as ET
import os
from metadata import load, AudioMetadata

LIBRARY_FILE = "library.xml"
tracks: list[AudioMetadata] = []

def save_library():
    root = ET.Element("Library")
    for t in tracks:
        ET.SubElement(root, "Track",
            Path=t.file_path, Title=t.title,
            Length=str(t.length), Bitrate=str(t.bitrate))
    ET.ElementTree(root).write(LIBRARY_FILE)

def load_library():
    if not os.path.exists(LIBRARY_FILE):
        return
    for el in ET.parse(LIBRARY_FILE).getroot():
        tracks.append(AudioMetadata(
            file_path=el.get("Path"), title=el.get("Title"),
            length=float(el.get("Length")), bitrate=float(el.get("Bitrate"))))
        listbox.insert(tk.END, el.get("Title") or el.get("Path"))

def open_file():
    path = filedialog.askopenfilename(
        filetypes=[("Audio Files", "*.mp3 *.flac *.wav *.ogg")])
    if not path:
        return
    track = load(path)
    tracks.append(track)
    listbox.insert(tk.END, track.title or path)
    save_library()

def on_select(event):
    idx = listbox.curselection()
    if not idx:
        return
    t = tracks[idx[0]]
    var_path.set(t.file_path)
    var_title.set(t.title)
    var_length.set(f"{t.length:.2f}s")
    var_bitrate.set(f"{t.bitrate:.0f} kbps")

# --- UI setup ---
root = tk.Tk()
root.title("Audio Tagger")
root.geometry("700x400")

frame_left = tk.Frame(root); frame_left.pack(side=tk.LEFT, fill=tk.BOTH)
frame_right = tk.Frame(root, padx=12); frame_right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

listbox = tk.Listbox(frame_left, width=30)
listbox.pack(fill=tk.BOTH, expand=True)
listbox.bind("<<ListboxSelect>>", on_select)
tk.Button(frame_left, text="Open File", command=open_file).pack(fill=tk.X)

var_path = tk.StringVar(); var_title = tk.StringVar()
var_length = tk.StringVar(); var_bitrate = tk.StringVar()

for label, var in [("Path", var_path), ("Title", var_title),
                   ("Length", var_length), ("Bitrate", var_bitrate)]:
    tk.Label(frame_right, text=label, anchor="w").pack(fill=tk.X)
    tk.Entry(frame_right, textvariable=var).pack(fill=tk.X, pady=(0, 8))

load_library()
root.mainloop()
