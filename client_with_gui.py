
import socket
import tkinter as tk
from tkinter import messagebox, simpledialog

class Client:
    def __init__(self):
        self.id = None
        self.socket = None

    def connect(self):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect(('localhost', 9000))

    def send(self, message):
        self.socket.send(message.encode())
        return self.socket.recv(2048).decode()

    def close(self):
        if self.socket:
            self.socket.close()

class BankingClientGUI:
    def __init__(self):
        self.client = Client()
        self.root = tk.Tk()
        self.root.title("Banking Client")
        self.root.geometry("400x500")
        self.login_screen()
        self.root.mainloop()

    def login_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        frame = tk.Frame(self.root)
        frame.pack(pady=100)

        tk.Label(frame, text="User ID").pack()
        self.id_entry = tk.Entry(frame)
        self.id_entry.pack()

        tk.Label(frame, text="Password").pack()
        self.pass_entry = tk.Entry(frame, show='*')
        self.pass_entry.pack()

        tk.Button(frame, text="Login", command=self.login).pack(pady=5)
        tk.Button(frame, text="Register", command=self.register).pack()

    def login(self):
        user = self.id_entry.get()
        pwd = self.pass_entry.get()

        try:
            self.client.connect()
            resp = self.client.send(f"LOGIN|{user},{pwd}")
            if resp == "LOGIN_SUCCESS":
                self.client.id = user
                self.dashboard()
            else:
                messagebox.showerror("Login Failed", "Invalid credentials")
                self.client.close()
        except:
            messagebox.showerror("Error", "Server not available")

    def register(self):
        user = self.id_entry.get()
        pwd = self.pass_entry.get()

        try:
            self.client.connect()
            resp = self.client.send(f"REGISTER|{user},{pwd}")
            if resp == "REGISTER_SUCCESS":
                messagebox.showinfo("Register", "Registration successful!")
            else:
                messagebox.showwarning("Register", "ID already exists")
            self.client.close()
        except:
            messagebox.showerror("Error", "Server not available")

    def dashboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text=f"Welcome {self.client.id}", font=('Arial', 18)).pack(pady=20)

        tk.Button(self.root, text="Check Balance", command=self.check_balance).pack(pady=5)
        tk.Button(self.root, text="Deposit", command=self.deposit).pack(pady=5)
        tk.Button(self.root, text="Withdraw", command=self.withdraw).pack(pady=5)
        tk.Button(self.root, text="Transfer", command=self.transfer).pack(pady=5)
        tk.Button(self.root, text="View History", command=self.history).pack(pady=5)
        tk.Button(self.root, text="Logout", command=self.logout).pack(pady=20)

    def check_balance(self):
        self.client.connect()
        result = self.client.send(f"BALANCE|{self.client.id}")
        self.client.close()
        messagebox.showinfo("Balance", f"Your balance is: ${result}")

    def deposit(self):
        amount = simpledialog.askstring("Deposit", "Enter deposit amount:")
        if amount and amount.isdigit():
            self.client.connect()
            res = self.client.send(f"DEPOSIT|{self.client.id},{amount}")
            self.client.close()
            if res == "DEPOSIT_SUCCESS":
                messagebox.showinfo("Success", "Deposit successful!")

    def withdraw(self):
        amount = simpledialog.askstring("Withdraw", "Enter withdrawal amount:")
        if amount and amount.isdigit():
            self.client.connect()
            res = self.client.send(f"WITHDRAW|{self.client.id},{amount}")
            self.client.close()
            if res == "WITHDRAW_SUCCESS":
                messagebox.showinfo("Success", "Withdrawal successful!")
            else:
                messagebox.showerror("Failed", "Insufficient funds")

    def transfer(self):
        recipient = simpledialog.askstring("Transfer", "Recipient ID:")
        amount = simpledialog.askstring("Transfer", "Amount to transfer:")
        if recipient and amount and amount.isdigit():
            self.client.connect()
            res = self.client.send(f"TRANSFER|{self.client.id},{recipient},{amount}")
            self.client.close()
            if res == "TRANSFER_SUCCESS":
                messagebox.showinfo("Success", "Transfer completed!")
            elif res == "INVALID_RECIPIENT":
                messagebox.showerror("Failed", "Invalid recipient")
            else:
                messagebox.showerror("Failed", "Insufficient funds")

    def history(self):
        self.client.connect()
        res = self.client.send(f"HISTORY|{self.client.id}")
        self.client.close()
        messagebox.showinfo("History", res)

    def logout(self):
        self.client.close()
        self.login_screen()

if __name__ == "__main__":
    BankingClientGUI()
