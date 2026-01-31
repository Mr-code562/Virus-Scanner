from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("Virus Scanner V6.7")
window.geometry("400x250")
label= Label(window, text = "Click the button to scan for viruses", font=("Arial", 12))
label.pack(pady=30)

def virus_alert():
    response = messagebox.askyesno("Virus Detected!!!",
                                   "Virus Found!\nDo you want to delete it?")
    if response:
        messagebox.showinfo("Success", "Virus deleted successfully.")
    else:
        messagebox.showwarning("Warning!", "Your system is at risk!")

scan_btn = Button(window, text = "Scan System", bg="red", fg = "white", 
                  font = ("Arial", 12), command=virus_alert)
scan_btn.pack(pady=20)
window.mainloop()