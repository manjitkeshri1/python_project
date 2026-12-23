from tkinter import Tk, Button, Entry, Label, Frame, Radiobutton, Checkbutton, StringVar, IntVar
from datetime import datetime

root = Tk()
root.title("Advanced Dashboard UI")
root.geometry("800x500") # Thoda bada aur clear aspect ratio
root.configure(bg="#121214")
root.resizable(False, False)

# --- THEME COLORS ---
BG_DARK = "#121214"
SIDEBAR_BG = "#1a1a1e"
CARD_BG = "#202024"
TEXT_MAIN = "#ffffff"
TEXT_MUTED = "#a0a0aa"
ACCENT_PURPLE = "#8b5cf6"
ACCENT_GREEN = "#10b981"

# --- FUNCTIONS ---
def update_status(text, color=TEXT_MUTED):
    status_label.config(text=text, fg=color)

def process_data():
    name = name_input.get()
    gender = gender_var.get()
    agreed = check_var.get()
    
    if name.strip() == "" or name == "Type your name here...":
        update_status("⚠️ Error: Name field cannot be empty!", "#ef4444")
        return
        
    if not agreed:
        update_status("⚠️ Error: You must accept the terms!", "#ef4444")
        return
        
    # Success Message
    salutation = "Mr." if gender == "Male" else "Ms."
    main_display.config(text=f"✨ Welcome, {salutation} {name}! ✨", fg=ACCENT_GREEN)
    update_status("✅ Data submitted successfully.", ACCENT_GREEN)

def reset_all():
    name_input.delete(0, 'end')
    add_placeholder(None)
    gender_var.set("Male")
    check_var.set(0)
    main_display.config(text="Welcome! Please fill the form.", fg=TEXT_MAIN)
    update_status("🔄 Interface reset done.")

# --- PLACEHOLDER LOGIC ---
def clear_placeholder(e):
    if name_input.get() == "Type your name here...":
        name_input.delete(0, 'end')
        name_input.config(fg=TEXT_MAIN)

def add_placeholder(e):
    if name_input.get() == "":
        name_input.insert(0, "Type your name here...")
        name_input.config(fg=TEXT_MUTED)

# --- 1. SIDEBAR FRAME ---
sidebar = Frame(root, bg=SIDEBAR_BG, width=220, height=500)
sidebar.place(x=0, y=0)

# Sidebar Content
logo_label = Label(sidebar, text="⚡ CORE UI", bg=SIDEBAR_BG, fg=ACCENT_PURPLE, font=('Helvetica', 18, 'bold'))
logo_label.place(x=20, y=30)

v_label = Label(sidebar, text="Version 2.0.4", bg=SIDEBAR_BG, fg=TEXT_MUTED, font=('Helvetica', 9))
v_label.place(x=20, y=65)

# Cute live date indicator in sidebar
current_date = datetime.now().strftime("%b %d, %Y")
date_label = Label(sidebar, text=f"📅 {current_date}", bg=SIDEBAR_BG, fg=TEXT_MUTED, font=('Helvetica', 11))
date_label.place(x=20, y=430)


# --- 2. MAIN CONTENT AREA ---
content_frame = Frame(root, bg=BG_DARK, width=580, height=500)
content_frame.place(x=220, y=0)

# Dynamic Header Display
main_display = Label(content_frame, text="Welcome! Please fill the form.", bg=BG_DARK, fg=TEXT_MAIN, font=('Helvetica', 20, 'bold'))
main_display.place(x=40, y=30)

# Input Card/Section
Label(content_frame, text="FULL NAME", bg=BG_DARK, fg=TEXT_MUTED, font=('Helvetica', 10, 'bold')).place(x=40, y=100)
name_input = Entry(content_frame, font=('Helvetica', 14), bg=CARD_BG, fg=TEXT_MUTED, bd=0, highlightthickness=1, highlightbackground="#3f3f46", highlightcolor=ACCENT_PURPLE)
name_input.place(x=40, y=125, width=380, height=40)
name_input.insert(0, "Type your name here...")

# Binding Placeholder events
name_input.bind("<FocusIn>", clear_placeholder)
name_input.bind("<FocusOut>", add_placeholder)

# --- 3. RADIO BUTTONS (Gender Selection) ---
Label(content_frame, text="GENDER", bg=BG_DARK, fg=TEXT_MUTED, font=('Helvetica', 10, 'bold')).place(x=40, y=190)
gender_var = StringVar(value="Male")

r1 = Radiobutton(content_frame, text="Male", variable=gender_var, value="Male", bg=BG_DARK, fg=TEXT_MAIN, activebackground=BG_DARK, activeforeground=TEXT_MAIN, selectcolor=CARD_BG, font=('Helvetica', 11))
r2 = Radiobutton(content_frame, text="Female", variable=gender_var, value="Female", bg=BG_DARK, fg=TEXT_MAIN, activebackground=BG_DARK, activeforeground=TEXT_MAIN, selectcolor=CARD_BG, font=('Helvetica', 11))
r1.place(x=40, y=215)
r2.place(x=130, y=215)

# --- 4. CHECKBUTTON (Terms & Conditions) ---
check_var = IntVar()
c1 = Checkbutton(content_frame, text="I agree to the terms and privacy policy", variable=check_var, bg=BG_DARK, fg=TEXT_MUTED, activebackground=BG_DARK, activeforeground=TEXT_MAIN, selectcolor=CARD_BG, font=('Helvetica', 10))
c1.place(x=40, y=270)

# --- 5. ACTION BUTTONS ---
b1 = Button(content_frame, text='Submit Data', font=('Helvetica', 12, 'bold'), fg='white', bg=ACCENT_PURPLE, bd=0, cursor="hand2", command=process_data)
b2 = Button(content_frame, text='Reset', font=('Helvetica', 12, 'bold'), fg='white', bg="#3f3f46", bd=0, cursor="hand2", command=reset_all)

b1.place(x=40, y=330, width=150, height=45)
b2.place(x=210, y=330, width=110, height=45)

# --- 6. BOTTOM STATUS BAR ---
status_bar = Frame(content_frame, bg=SIDEBAR_BG, width=580, height=30)
status_bar.place(x=0, y=470)
status_label = Label(status_bar, text="🟢 System Ready", bg=SIDEBAR_BG, fg=TEXT_MUTED, font=('Helvetica', 10))
status_label.place(x=15, y=4)

# Keyboard Binding
root.bind('<Return>', lambda event: process_data())

root.mainloop()
