import tkinter as tk
from datetime import datetime, timedelta
import time
import json
import os

DATA_FILE = "study_time.json"

class StudyTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📚 勉強タイマー 📚")
        self.root.geometry("400x500")
        self.root.config(bg="#FFF2E6")  # 背景色

        # タイマー変数
        self.start_time = None
        self.elapsed_time = 0
        self.running = False
        self.total_time_all = 0
        self.total_time_today = 0
        self.today_date = datetime.today().strftime("%Y-%m-%d")

        self.load_data()

        # タイマー表示フレーム
        self.timer_frame = tk.Frame(root, bg="#FFF2E6")
        self.timer_frame.pack(pady=30)

        self.timer_label = tk.Label(
            self.timer_frame, text="00:00:00",
            font=("Comic Sans MS", 30, "bold"),
            bg="#FFD7BA", fg="#FF6F61",
            width=10, relief="flat", bd=0
        )
        self.timer_label.pack()

        # ボタンフレーム
        self.button_frame = tk.Frame(root, bg="#FFF2E6")
        self.button_frame.pack(pady=20)

        btn_style = {
            "font": ("Comic Sans MS", 10, "bold"),
            "width": 8, "height": 2,
            "bd": 0, "relief": "flat"
        }

        self.start_button = tk.Button(
            self.button_frame, text="スタート",
            bg="#FFB347", fg="white",
            command=self.start, **btn_style
        )
        self.start_button.grid(row=0, column=0, padx=5, pady=5)

        self.stop_button = tk.Button(
            self.button_frame, text="ストップ",
            bg="#FF6961", fg="white",
            command=self.stop, **btn_style
        )
        self.stop_button.grid(row=0, column=1, padx=5, pady=5)

        self.record_button = tk.Button(
            self.button_frame, text="記録",
            bg="#6FCF97", fg="white",
            command=self.record, **btn_style
        )
        self.record_button.grid(row=0, column=2, padx=5, pady=5)

        # トータル時間表示フレーム
        self.total_frame = tk.Frame(root, bg="#FFF2E6")
        self.total_frame.pack(pady=20)

        self.total_all_label = tk.Label(
            self.total_frame,
            text="これまでのトータル時間: " + str(timedelta(seconds=int(self.total_time_all))),
            font=("Comic Sans MS", 12),
            bg="#FFF2E6", fg="#333"
        )
        self.total_all_label.pack(pady=5)

        self.total_today_label = tk.Label(
            self.total_frame,
            text="今日のトータル時間: " + str(timedelta(seconds=int(self.total_time_today))),
            font=("Comic Sans MS", 12),
            bg="#FFF2E6", fg="#333"
        )
        self.total_today_label.pack(pady=5)

        self.update_timer()

    def start(self):
        if not self.running:
            self.start_time = time.time() - self.elapsed_time
            self.running = True

    def stop(self):
        if self.running:
            self.elapsed_time = time.time() - self.start_time
            self.running = False

    def record(self):
        if self.running:
            self.stop()
        self.total_time_all += self.elapsed_time
        self.total_time_today += self.elapsed_time
        self.elapsed_time = 0
        self.timer_label.config(text="00:00:00")
        self.update_labels()
        self.save_data()

    def update_labels(self):
        self.total_all_label.config(
            text="これまでのトータル時間: " + str(timedelta(seconds=int(self.total_time_all)))
        )
        self.total_today_label.config(
            text="今日のトータル時間: " + str(timedelta(seconds=int(self.total_time_today)))
        )

    def update_timer(self):
        if self.running:
            self.elapsed_time = time.time() - self.start_time
            self.timer_label.config(text=str(timedelta(seconds=int(self.elapsed_time))))
        self.root.after(1000, self.update_timer)

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                self.total_time_all = data.get("total_time_all", 0)
                last_date = data.get("last_date", self.today_date)
                last_day_time = data.get("total_time_today", 0)
                if last_date == self.today_date:
                    self.total_time_today = last_day_time
                else:
                    self.total_time_today = 0

    def save_data(self):
        data = {
            "total_time_all": self.total_time_all,
            "total_time_today": self.total_time_today,
            "last_date": self.today_date
        }
        with open(DATA_FILE, "w") as f:
            json.dump(data, f)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudyTimerApp(root)
    root.mainloop()
