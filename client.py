# client.py
import socket


def is_valid_amount(amount):
    try:
        amt = float(amount)
        return amt > 0
    except ValueError:
        return False


def run_client():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(('localhost', 9000))

            while True:
                print("\n--- Main Menu ---")
                print("1. Register")
                print("2. Login")
                print("3. Exit")
                choice = input("Choose: ").strip()

                if choice == "1":
                    user = input("Enter new ID: ").strip()
                    pwd = input("Enter password: ").strip()
                    if user and pwd:
                        s.send(f"REGISTER|{user},{pwd}".encode())
                        response = s.recv(2048).decode()
                        print(f"Server: {response}")
                    else:
                        print("Error: ID and password cannot be empty.")

                elif choice == "2":
                    user = input("Enter ID: ").strip()
                    pwd = input("Enter password: ").strip()
                    if not user or not pwd:
                        print("Error: ID and password cannot be empty.")
                        continue

                    s.send(f"LOGIN|{user},{pwd}".encode())
                    response = s.recv(2048).decode()
                    print(f"Server: {response}")

                    if response == "LOGIN_SUCCESS":
                        while True:
                            print("\n--- Banking Menu ---")
                            print("1. Balance")
                            print("2. Deposit")
                            print("3. Withdraw")
                            print("4. Transfer")
                            print("5. History")
                            print("6. Logout")
                            ch = input("Option: ").strip()

                            if ch == "1":
                                s.send(b"BALANCE|")
                                print("Balance:", s.recv(2048).decode())
                            elif ch == "2":
                                amt = input("Amount: ").strip()
                                if is_valid_amount(amt):
                                    s.send(f"DEPOSIT|{int(float(amt))}".encode())
                                    print("Server:", s.recv(2048).decode())
                                else:
                                    print("Error: Enter a valid amount.")
                            elif ch == "3":
                                amt = input("Amount: ").strip()
                                if is_valid_amount(amt):
                                    s.send(f"WITHDRAW|{int(float(amt))}".encode())
                                    print("Server:", s.recv(2048).decode())
                                else:
                                    print("Error: Enter a valid amount.")
                            elif ch == "4":
                                r = input("Recipient ID: ").strip()
                                amt = input("Amount: ").strip()
                                if r and is_valid_amount(amt):
                                    s.send(f"TRANSFER|{r},{int(float(amt))}".encode())
                                    print("Server:", s.recv(2048).decode())
                                else:
                                    print("Error: Enter valid recipient and amount.")
                            elif ch == "5":
                                s.send(b"HISTORY|")
                                print("Transaction History:\n", s.recv(4096).decode())
                            elif ch == "6":
                                s.send(b"LOGOUT|")
                                print(s.recv(2048).decode())
                                break
                            else:
                                print("Invalid option.")
                    else:
                        print("Login failed.")
                elif choice == "3":
                    print("Exiting client...")
                    break
                else:
                    print("Invalid choice.")
    except KeyboardInterrupt:
        print("\nClient exited by user.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    run_client()
