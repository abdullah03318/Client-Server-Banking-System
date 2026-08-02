
import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

accounts = {}  # user_id: {password, balance, history}

class BankingServerGUI:
    def __init__(self, host='localhost', port=9000):
        self.host = host
        self.port = port
        self.window = tk.Tk()
        self.window.title("Banking Server Monitor")
        self.window.geometry("600x400")
        
        self.log_area = scrolledtext.ScrolledText(self.window, wrap=tk.WORD, font=('Consolas', 10))
        self.log_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.log("Server starting...")
        
        self.start_server()

    def log(self, message):
        self.log_area.insert(tk.END, message + "\n")
        self.log_area.see(tk.END)

    def handle_client(self, conn, addr):
        self.log(f"[CONNECTED] {addr}")
        try:
            while True:
                data = conn.recv(1024).decode()
                if not data:
                    break

                parts = data.strip().split('|')
                command = parts[0]

                if command == "REGISTER":
                    user_id, password = parts[1].split(',')
                    if user_id in accounts:
                        conn.send(b"ID_EXISTS")
                        self.log(f"[FAILED REGISTER] {user_id} exists")
                    else:
                        accounts[user_id] = {"password": password, "balance": 0, "history": []}
                        conn.send(b"REGISTER_SUCCESS")
                        self.log(f"[REGISTERED] {user_id}")

                elif command == "LOGIN":
                    user_id, password = parts[1].split(',')
                    if user_id in accounts and accounts[user_id]["password"] == password:
                        conn.send(b"LOGIN_SUCCESS")
                        self.log(f"[LOGIN] {user_id}")
                        self.session_handler(conn, user_id)
                    else:
                        conn.send(b"LOGIN_FAILED")
                        self.log(f"[FAILED LOGIN] {user_id}")

        except Exception as e:
            self.log(f"[ERROR] {e}")
        finally:
            conn.close()

    def session_handler(self, conn, user_id):
        while True:
            try:
                data = conn.recv(1024).decode()
                if not data:
                    break

                cmd, args = data.split('|', 1)

                if cmd == "BALANCE":
                    conn.send(str(accounts[user_id]["balance"]).encode())

                elif cmd == "DEPOSIT":
                    amount = int(args.split(',')[1])
                    accounts[user_id]["balance"] += amount
                    accounts[user_id]["history"].append(f"Deposited ${amount}")
                    conn.send(b"DEPOSIT_SUCCESS")
                    self.log(f"[DEPOSIT] {user_id} +${amount}")

                elif cmd == "WITHDRAW":
                    amount = int(args.split(',')[1])
                    if amount <= accounts[user_id]["balance"]:
                        accounts[user_id]["balance"] -= amount
                        accounts[user_id]["history"].append(f"Withdrew ${amount}")
                        conn.send(b"WITHDRAW_SUCCESS")
                        self.log(f"[WITHDRAW] {user_id} -${amount}")
                    else:
                        conn.send(b"INSUFFICIENT_FUNDS")

                elif cmd == "TRANSFER":
                    _, recipient, amount_str = args.split(',')
                    amount = int(amount_str)
                    if recipient in accounts and amount <= accounts[user_id]["balance"]:
                        accounts[user_id]["balance"] -= amount
                        accounts[recipient]["balance"] += amount
                        accounts[user_id]["history"].append(f"Transferred ${amount} to {recipient}")
                        conn.send(b"TRANSFER_SUCCESS")
                        self.log(f"[TRANSFER] {user_id} -> {recipient} ${amount}")
                    else:
                        conn.send(b"INVALID_RECIPIENT" if recipient not in accounts else b"INSUFFICIENT_FUNDS")

                elif cmd == "HISTORY":
                    history = "\n".join(accounts[user_id]["history"])
                    conn.send(history.encode() if history else b"No transactions yet.")

            except:
                break
        conn.close()

    def start_server(self):
        def server_thread():
            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.bind((self.host, self.port))
            server.listen(5)
            self.log(f"[STARTED] Server listening on {self.host}:{self.port}")
            while True:
                conn, addr = server.accept()
                threading.Thread(target=self.handle_client, args=(conn, addr), daemon=True).start()

        threading.Thread(target=server_thread, daemon=True).start()

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    BankingServerGUI().run()
