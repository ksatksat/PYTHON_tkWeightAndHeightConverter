import tkinter as tk
from tkinter import messagebox

def convert_metrics():
    try:
        # 1. Height Conversion Logic
        ft = float(entry_feet.get()) if entry_feet.get() else 0
        inch = float(entry_inches.get()) if entry_inches.get() else 0
        
        total_meters = (ft * 0.3048) + (inch * 0.0254)
        label_height_res.config(text=f"{total_meters:.2f} Meters", fg="#007bff")

        # 2. Weight Conversion Logic
        lbs = float(entry_pounds.get()) if entry_pounds.get() else 0
        total_kg = lbs * 0.453592
        label_weight_res.config(text=f"{total_kg:.2f} Kilograms", fg="#28a745")
        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers!")

# --- GUI Setup ---
root = tk.Tk()
root.title("US to Metric Converter")
root.geometry("350x400")
root.configure(padx=20, pady=20)

# --- Height Section ---
tk.Label(root, text="HEIGHT", font=("Arial", 10, "bold")).pack(pady=5)
frame_height = tk.Frame(root)
frame_height.pack()

tk.Label(frame_height, text="Feet:").grid(row=0, column=0)
entry_feet = tk.Entry(frame_height, width=5)
entry_feet.grid(row=0, column=1, padx=5)

tk.Label(frame_height, text="Inches:").grid(row=0, column=2)
entry_inches = tk.Entry(frame_height, width=5)
entry_inches.grid(row=0, column=3, padx=5)

label_height_res = tk.Label(root, text="0.00 Meters", font=("Arial", 12))
label_height_res.pack(pady=10)

tk.Frame(root, height=2, bd=1, relief="sunken").pack(fill="x", pady=15)

# --- Weight Section ---
tk.Label(root, text="WEIGHT", font=("Arial", 10, "bold")).pack(pady=5)
frame_weight = tk.Frame(root)
frame_weight.pack()

tk.Label(frame_weight, text="Pounds (lbs):").grid(row=0, column=0)
entry_pounds = tk.Entry(frame_weight, width=10)
entry_pounds.grid(row=0, column=1, padx=5)

label_weight_res = tk.Label(root, text="0.00 Kilograms", font=("Arial", 12))
label_weight_res.pack(pady=10)

# --- Button ---
btn_convert = tk.Button(root, text="CONVERT NOW", command=convert_metrics, 
                        bg="#333", fg="white", font=("Arial", 10, "bold"), pady=5)
btn_convert.pack(fill="x", pady=20)

root.mainloop()