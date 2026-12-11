import tkinter as tk
from tkinter import filedialog
import os
import shutil

# ---------------- WINDOW ----------------
window = tk.Tk()
window.title("Auto File Sorter")
window.geometry("400x320")

# Store selected folder
folder_path = tk.StringVar()

# ---------------- FUNCTIONS ----------------

# Select folder function
def select_folder():
    folder = filedialog.askdirectory()
    folder_path.set(folder)

# Sort files function
def sort_files():
    path = folder_path.get()
    count = 0

    # If no folder selected
    if not path:
        status_label.config(text="Please select a folder first!")
        return

    # Loop through files
    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):

            # File categories
            if file.lower().endswith((".jpg", ".png", ".jpeg")):
                folder = os.path.join(path, "Images")

            elif file.lower().endswith((".pdf", ".docx", ".txt")):
                folder = os.path.join(path, "Documents")

            elif file.lower().endswith((".mp4", ".mkv")):
                folder = os.path.join(path, "Videos")

            elif file.lower().endswith((".mp3", ".wav")):
                folder = os.path.join(path, "Audio")

            else:
                continue

            # Create folder if not exists
            if not os.path.exists(folder):
                os.makedirs(folder)

            # Move file
            shutil.move(file_path, os.path.join(folder, file))
            count += 1

    # Show result
    status_label.config(text=f"{count} files sorted successfully ✅")

# ---------------- GUI ----------------

# Title
title = tk.Label(window, text="Auto File Sorter", font=("Arial", 16))
title.pack(pady=20)

# Select folder button
select_button = tk.Button(window, text="Select Folder", command=select_folder)
select_button.pack(pady=10)

# Show folder path
folder_label = tk.Label(window, textvariable=folder_path, wraplength=350)
folder_label.pack(pady=10)

# Status message
status_label = tk.Label(window, text="")
status_label.pack(pady=5)

# Sort button
sort_button = tk.Button(window, text="Sort Files", command=sort_files)
sort_button.pack(pady=20)

# Run app
window.mainloop()