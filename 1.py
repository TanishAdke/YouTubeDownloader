import tkinter as tk
import customtkinter as ctk
import yt_dlp as youtube_dl
from urllib.parse import urlparse, parse_qs
import os
import threading
from tkinter import filedialog  # Import filedialog for folder selection

# Initialize global variables
custom_folder = None
downloaded_file_path = None

# UI Setup
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

# Create main app window
app = ctk.CTk()
app.geometry("850x750")
app.title("YouTube Downloader")

# Load custom font using CTkFont from customtkinter
custom_font = ctk.CTkFont(family="LEMONMILK-Regular", size=14)  # Replace "Doto" with your actual font family

# Function to clean and validate the YouTube URL
def clean_url(url):
    parsed = urlparse(url)
    video_id = parse_qs(parsed.query).get("v")
    return f"https://www.youtube.com/watch?v={video_id[0]}" if video_id else url

# Function to update progress bar during download
def update_progress(data):
    if data['status'] == 'downloading':
        downloaded = data.get('downloaded_bytes', 0)
        total = data.get('total_bytes', 1)
        percent = min(max((downloaded / total) * 100, 0), 100)
        app.after(10, lambda: update_progress_ui(percent))

# Function to update progress bar UI smoothly
def update_progress_ui(percent):
    progress_label.configure(text=f"{percent:.1f}%")
    progress_bar.set(percent / 100)

# Function to start the download in a separate thread
def start_download_thread():
    threading.Thread(target=download_video, daemon=True).start()

# Function to handle the video download
def download_video():
    global downloaded_file_path
    
    video_url = clean_url(url_entry.get())
    output_dir = custom_folder if custom_folder else os.path.expanduser("~/downloads")
    file_format = "mp4" if video_radio_var.get() else "mp3" 
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    options = {
        'format': 'bestvideo+bestaudio/best' if file_format == "mp4" else 'bestaudio/best',
        'outtmpl': os.path.join(output_dir, f'%(title)s.{file_format}'),
        'merge_output_format': 'mp4' if file_format == "mp4" else None,
        'progress_hooks': [update_progress],
    }

    progress_label.configure(text="0%")
    progress_bar.set(0)
    try:
        with youtube_dl.YoutubeDL(options) as ydl:
            ydl.download([video_url])
            downloaded_file_path = ydl.prepare_filename(ydl.extract_info(video_url))
        
        status_label.configure(text="Downloaded successfully!", text_color="green")
        open_button.configure(state="normal")
    except Exception as e:
        status_label.configure(text=f"Error: {str(e)}", text_color="red")

# Function to reset the UI for a new download
def reset_ui():
    global downloaded_file_path
    downloaded_file_path = None
    url_entry.delete(0, tk.END)
    progress_label.configure(text="0%")
    progress_bar.set(0)
    status_label.configure(text="", text_color="white")
    open_button.configure(state="disabled")

# Function to let the user choose a custom download folder
def choose_folder():
    global custom_folder
    custom_folder = filedialog.askdirectory()
    if custom_folder:
        folder_label.configure(text=f"Folder: {custom_folder}")

# Function to open the downloaded file with the default application
def open_file():
    if downloaded_file_path:
        try:
            os.startfile(downloaded_file_path)
        except Exception as e:
            status_label.configure(text=f"Error opening file: {str(e)}", text_color="red")

# UI Elements (Use the custom font for all widgets that support it)
url_label = ctk.CTkLabel(app, text="Enter a YouTube Link", font=custom_font, text_color="#fff")
url_label.pack(pady=(20, 10))

url_entry = ctk.CTkEntry(app, width=450, height=45, font=custom_font, border_width=2, corner_radius=12)
url_entry.pack(pady=(0, 20))

video_radio_var = tk.BooleanVar(value=True)
video_radio = ctk.CTkRadioButton(app, text="Download as MP4", variable=video_radio_var, value=True, font=custom_font, corner_radius=10)
audio_radio = ctk.CTkRadioButton(app, text="Download as MP3", variable=video_radio_var, value=False, font=custom_font, corner_radius=10)

video_radio.pack(pady=(0, 10))
audio_radio.pack(pady=(0, 20))

choose_folder_button = ctk.CTkButton(app, text="Choose Folder", font=custom_font, command=choose_folder, width=200, height=45, corner_radius=12)
choose_folder_button.pack(pady=(10, 20))

folder_label = ctk.CTkLabel(app, text="Folder: None", font=custom_font, text_color="white")
folder_label.pack(pady=(5, 20))

status_label = ctk.CTkLabel(app, text="", font=custom_font, text_color="white", fg_color="#333333", corner_radius=8)
status_label.pack(pady=(10, 10))

progress_label = ctk.CTkLabel(app, text="0%", font=custom_font, text_color="white", bg_color="#333333")
progress_label.pack(pady=(10, 10))

progress_bar = ctk.CTkProgressBar(app, width=450, height=25, corner_radius=12)
progress_bar.set(0)
progress_bar.pack(pady=(5, 20))

download_button = ctk.CTkButton(app, text="Download", font=custom_font, command=start_download_thread, width=200, height=45, corner_radius=12)
download_button.pack(pady=(10, 20))

reset_button = ctk.CTkButton(app, text="Reset", font=custom_font, command=reset_ui, width=200, height=45, corner_radius=12)
reset_button.pack(pady=(10, 20))

open_button = ctk.CTkButton(app, text="Open", font=custom_font, command=open_file, width=200, height=45, corner_radius=12, state="disabled")
open_button.pack(pady=(10, 20))

app.mainloop()
