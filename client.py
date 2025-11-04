import socket
import threading
import time
import tkinter as tk
from tkinter import scrolledtext

HOST = '127.0.0.1'
PORT = 12345
SYNC_INTERVAL = 5  # seconds

class ChatClient:
    def __init__(self, master):
        self.master = master
        self.master.title("Chat Application")

        # Chat window
        self.chat_window = scrolledtext.ScrolledText(master, state='disabled', width=60, height=20)
        self.chat_window.pack(padx=10, pady=10)

        # Message input
        self.msg_entry = tk.Entry(master, width=50)
        self.msg_entry.pack(padx=10, pady=5)
        self.msg_entry.bind("<Return>", self.send_message)

        # Time labels
        self.local_time_label = tk.Label(master, text="")
        self.local_time_label.pack()

        self.server_time_label = tk.Label(master, text="")
        self.server_time_label.pack()

        # Connect to server
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect((HOST, PORT))

        # Time offset initialization
        self.time_offset = 0

        # Start threads
        threading.Thread(target=self.receive_messages, daemon=True).start()
        threading.Thread(target=self.sync_time, daemon=True).start()
        threading.Thread(target=self.update_time_labels, daemon=True).start()

    def send_message(self, event=None):
        msg = self.msg_entry.get()
        if msg:
            timestamp = time.time() + self.time_offset
            formatted = f"[{time.strftime('%H:%M:%S', time.localtime(timestamp))}] {msg}"
            self.client_socket.send(formatted.encode())

            self.chat_window.config(state='normal')
            self.chat_window.insert(tk.END, f"You: {formatted}\n")
            self.chat_window.config(state='disabled')
            self.msg_entry.delete(0, tk.END)

    def receive_messages(self):
        while True:
            try:
                msg = self.client_socket.recv(1024).decode()
                if msg:
                    self.chat_window.config(state='normal')
                    self.chat_window.insert(tk.END, msg + "\n")
                    self.chat_window.config(state='disabled')
            except:
                break

    def sync_time(self):
        while True:
            try:
                t0 = time.time()
                self.client_socket.send("TIME_REQUEST".encode())
                server_time = float(self.client_socket.recv(1024).decode())
                t2 = time.time()

                # Cristian’s Algorithm (RTT correction)
                rtt = t2 - t0
                adjusted = server_time + (rtt / 2)
                self.time_offset = adjusted - t2

            except:
                break

            time.sleep(SYNC_INTERVAL)

    def update_time_labels(self):
        while True:
            local_time = time.time()
            synced_time = local_time + self.time_offset
            self.local_time_label.config(text=f"Local Time:  {time.strftime('%H:%M:%S', time.localtime(local_time))}")
            self.server_time_label.config(text=f"Server Time: {time.strftime('%H:%M:%S', time.localtime(synced_time))}")
            time.sleep(1)

if __name__ == "__main__":
    root = tk.Tk()
    ChatClient(root)
    root.mainloop()
