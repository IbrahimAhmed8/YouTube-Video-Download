from tkinter import *
from pytube import YouTube

root = Tk()
root.geometry("500x300")
root.resizable(0, 0)
root.title("Youtube Downloader by Ibrahim Ahmed")
root.config(bg="#f2f2f2") 
Label(root, text="Youtube Downloader", font="arial 20 bold", bg="#f2f2f2", fg="#333").pack(pady=10)

link = StringVar()

Label(root, text="Paste link here:", font="arial 15 bold", bg="#f2f2f2", fg="#333").pack()
Entry(root, width=50, textvariable=link, font="arial 12").pack(pady=5)

def high():
    url = YouTube(str(link.get()))
    video = url.streams.get_highest_resolution()
    video.download()
    Label(root, text="Downloaded!", font="arial 15 bold", fg="green", bg="#f2f2f2").pack(pady=10)

def low():
    url = YouTube(str(link.get()))
    video = url.streams.get_lowest_resolution()
    video.download()
    Label(root, text="Downloaded!", font="arial 15 bold", fg="green", bg="#f2f2f2").pack(pady=10)

def audioonly():
    url = YouTube(str(link.get()))
    video = url.streams.get_audio_only()
    video.download()
    Label(root, text="Downloaded!", font="arial 15 bold", fg="green", bg="#f2f2f2").pack(pady=10)

button_frame = Frame(root, bg="#f2f2f2")
button_frame.pack(pady=20)

Button(button_frame, text="High Resolution", font="arial 12 bold", bg="#e74c3c", fg="white", padx=10, pady=5, command=high).grid(row=0, column=0, padx=10)
Button(button_frame, text="Low Resolution", font="arial 12 bold", bg="#3498db", fg="white", padx=10, pady=5, command=low).grid(row=0, column=1, padx=10)
Button(button_frame, text="Audio Only", font="arial 12 bold", bg="#f1c40f", fg="black", padx=10, pady=5, command=audioonly).grid(row=0, column=2, padx=10)

root.mainloop()

