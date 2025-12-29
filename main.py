import tkinter as tk
from tkinter import simpledialog, messagebox, Toplevel, Scrollbar, Canvas, Frame
import subprocess
import os
from PIL import Image, ImageTk

# ---------------- FUNCTIONS ---------------- #

def capture_faces():
    username = simpledialog.askstring("Input", "Enter username:")
    if username:
        subprocess.run(["python", "capture_faces.py"], input=f"{username}\n", text=True)
        messagebox.showinfo("Success", "Face capture completed.")
    else:
        messagebox.showerror("Error", "Username cannot be empty.")

def train_model():
    result = subprocess.run(["python", "train_model.py"], capture_output=True, text=True)
    if result.returncode == 0:
        messagebox.showinfo("Success", "Training completed.\nModel saved as trainer.yml")
    else:
        messagebox.showerror("Error", result.stderr)

def recognize_faces():
    subprocess.Popen(["python", "recognize_faces.py"])
    messagebox.showinfo("Info", "Face recognition started.\nClose camera window to stop.")

def view_dataset():
    dataset_path = "dataset"
    if not os.path.exists(dataset_path):
        messagebox.showerror("Error", "Dataset folder not found.")
        return

    images = [f for f in os.listdir(dataset_path) if f.endswith(('.jpg', '.png', '.jpeg'))]
    if not images:
        messagebox.showinfo("Info", "No images found.")
        return

    win = Toplevel(root)
    win.title("Dataset Viewer")
    win.geometry("850x600")

    canvas = Canvas(win)
    scrollbar = Scrollbar(win, orient="vertical", command=canvas.yview)
    frame = Frame(canvas)

    frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    row, col = 0, 0
    for img_file in images:
        try:
            img = Image.open(os.path.join(dataset_path, img_file))
            img.thumbnail((120, 120))
            photo = ImageTk.PhotoImage(img)
            lbl = tk.Label(frame, image=photo)
            lbl.image = photo
            lbl.grid(row=row, column=col, padx=10, pady=10)
            col += 1
            if col == 5:
                col = 0
                row += 1
        except:
            pass

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("Face Recognition System")
root.geometry("420x520")
root.configure(bg="#F4F6F8")
root.resizable(False, False)

# Header
header = tk.Label(
    root,
    text="FACE RECOGNITION SYSTEM",
    font=("Segoe UI", 16, "bold"),
    bg="#F4F6F8",
    fg="#0B2C4D"
)
header.pack(pady=25)

# Buttons container
container = tk.Frame(root, bg="#F4F6F8")
container.pack(padx=30, fill="x")

def create_button(text, command):
    btn = tk.Button(
        container,
        text=text,
        font=("Segoe UI", 13, "bold"),
        bg="#E9F1FA",
        fg="#0B2C4D",
        relief="flat",
        padx=20,
        pady=18,
        command=command,
        cursor="hand2"
    )
    btn.pack(fill="x", pady=10)
    return btn

create_button("📷  Capture Faces", capture_faces)
create_button("🧠  Train Model", train_model)
create_button("👁️  Recognize Faces", recognize_faces)
create_button("🗂️  View Dataset", view_dataset)

# Footer
footer = tk.Label(
    root,
    text="© Face Recognition Project",
    font=("Segoe UI", 9),
    bg="#F4F6F8",
    fg="gray"
)
footer.pack(side="bottom", pady=12)

root.mainloop()
