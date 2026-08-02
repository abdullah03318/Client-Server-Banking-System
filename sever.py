# server.py
import socket
import threading

accounts = {}  # user_id: {password, balance, history}


def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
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
                else:
                    accounts[user_id] = {"password": password, "balance": 0, "history": []}
                    conn.send(b"REGISTER_SUCCESS")

            elif command == "LOGIN":
                user_id, password = parts[1].split(',')
                if user_id in accounts and accounts[user_id]["password"] == password:
                    conn.send(b"LOGIN_SUCCESS")
                    session_active = session_handler(conn, user_id)
                    if not session_active:
                        continue  # Allow re-login or register after logout
                    else:
                        break  # If session ends unexpectedly
                else:
                    conn.send(b"LOGIN_FAILED")

            else:
                conn.send(b"INVALID_COMMAND")
    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        conn.close()


def session_handler(conn, user_id):
    while True:
        try:
            data = conn.recv(1024).decode()
            if not data:
                return True  # Unexpected disconnect

            parts = data.strip().split('|')
            cmd = parts[0]
            args = parts[1] if len(parts) > 1 else ""

            if cmd == "BALANCE":
                conn.send(str(accounts[user_id]["balance"]).encode())

            elif cmd == "DEPOSIT":
                amount = int(args)
                accounts[user_id]["balance"] += amount
                accounts[user_id]["history"].append(f"Deposited ${amount}")
                conn.send(b"DEPOSIT_SUCCESS")

            elif cmd == "WITHDRAW":
                amount = int(args)
                if amount <= accounts[user_id]["balance"]:
                    accounts[user_id]["balance"] -= amount
                    accounts[user_id]["history"].append(f"Withdrew ${amount}")
                    conn.send(b"WITHDRAW_SUCCESS")
                else:
                    conn.send(b"INSUFFICIENT_FUNDS")

            elif cmd == "TRANSFER":
                recipient, amount_str = args.split(',')
                amount = int(amount_str)
                if recipient in accounts and amount <= accounts[user_id]["balance"]:
                    accounts[user_id]["balance"] -= amount
                    accounts[recipient]["balance"] += amount
                    accounts[user_id]["history"].append(f"Transferred ${amount} to {recipient}")
                    accounts[recipient]["history"].append(f"Received ${amount} from {user_id}")
                    conn.send(b"TRANSFER_SUCCESS")
                else:
                    conn.send(b"INVALID_RECIPIENT" if recipient not in accounts else b"INSUFFICIENT_FUNDS")

            elif cmd == "HISTORY":
                history = "\n".join(accounts[user_id]["history"])
                conn.send(history.encode() if history else b"No transactions yet.")

            elif cmd == "LOGOUT":
                conn.send(b"LOGOUT_SUCCESS")
                return False  # Normal logout

            else:
                conn.send(b"INVALID_COMMAND")
        except Exception as e:
            print(f"[SESSION ERROR] {e}")
            return True  # Session ended unexpectedly


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 9000))
    server.listen(500)
    print("[STARTED] Banking server running on port 9000")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()


if __name__ == "__main__":
    start_server()
