import tkinter as tk


def countdown(time_left):
    if time_left > 0:
        label.config(text=f"เหลือเวลา: {time_left} วินาที")
        root.after(1000, countdown, time_left - 1)  
    else:
        
        label.config(text=
            "ชื่อ - นามสกุล : ธาวิน ลาภสมบัติศิริ\n"
            "ชื่อเล่น : ไนท์\n"
            "ห้องเรียน : ม.5/8\n"
            "แผนการเรียน : วิทย์ - คณิต\n"
            "อยากเรียนคณะ : วิศวกรรมการบิน"
        )

root = tk.Tk()
root.title("นับเวลาถอยหลัง")
root.geometry("400x250")

label = tk.Label(root, text="", font=("TH Sarabun New", 18), justify="left")
label.pack(pady=40)


countdown(10)

root.mainloop()