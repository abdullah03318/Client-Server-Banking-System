# Client-Server-Banking-System
A Python-based client–server banking system using TCP sockets, Tkinter GUI, and multithreading for account and transaction management.

# 🏦 Client–Server Banking System

A Python-based **Client–Server Banking System** developed using **TCP socket programming, Tkinter, and multithreading**.

The project demonstrates how multiple clients can communicate with a centralized server over a network. Users can register, log in, view account information, perform banking operations, and access transaction-related information through a graphical user interface.

The server is responsible for handling client connections, processing requests, managing account information, and coordinating communication between connected clients.

---

## 📌 Project Overview

The application follows a client–server architecture.

The client application provides a graphical interface through which users can interact with the banking system. The server listens for incoming TCP connections and processes requests received from clients.

The project demonstrates important computer networking concepts, including:

* TCP communication
* Socket programming
* Client–server architecture
* Multiple client handling
* Concurrent connections
* Request and response communication
* Network packet analysis

---

## ✨ Features

* Client–server communication
* TCP socket connection
* User registration
* User login and authentication
* Account balance viewing
* Deposit functionality
* Withdrawal functionality
* Transaction history
* Multiple client support
* Graphical client interface
* Graphical server monitoring interface
* Server-side request handling
* Concurrent client communication

> Keep only the features that are implemented in your final project. Remove any feature that is not available.

---

## 🛠️ Technologies Used

| Technology           | Purpose                      |
| -------------------- | ---------------------------- |
| Python               | Application development      |
| TCP Sockets          | Client–server communication  |
| Tkinter              | Graphical user interface     |
| Multithreading       | Handling multiple clients    |
| Wireshark            | Network packet analysis      |
| JSON or file storage | Data storage, if implemented |

---

## 🏗️ System Architecture

```text
                    ┌──────────────────┐
                    │  Banking Client  │
                    │   Tkinter GUI    │
                    └────────┬─────────┘
                             │
                             │ TCP Connection
                             │
                    ┌────────▼─────────┐
                    │                  │
                    │  Banking Server  │
                    │ Python + Sockets │
                    │                  │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │ Account Data and │
                    │ Transaction Data │
                    └──────────────────┘
```

The server can handle connections from multiple clients:

```text
Client 1 ───┐
            │
Client 2 ───┼────► Banking Server ───► Account Data
            │
Client 3 ───┘
```

---

## 📂 Project Structure

The repository may contain files similar to the following:

```text
Client-Server-Banking-System/
│
├── client/
│   ├── client_with_gui.py
│   └── client.py
│
├── server/
│   ├── server_with_gui.py
│   └── server.py
│
├── functional/
│   ├── client.py
│   └── server.py
│
├── network-captures/
│   ├── banking-traffic.pcapng
│   └── client-server-communication.pcapng
│
├── screenshots/
│   ├── client-login.png
│   ├── banking-dashboard.png
│   └── server-monitor.png
│
├── docs/
│   └── architecture-diagram.png
│
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

Keep the original file names if they are different.

---

## ⚙️ Requirements

Install:

* Python 3.10 or later
* Tkinter
* Wireshark, optional for packet analysis
* A modern operating system such as Windows, Linux, or macOS

Check your Python version:

```bash
python --version
```

If `python` does not work on Windows, use:

```bash
py --version
```

---

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Client-Server-Banking-System.git
```

Or download the repository as a ZIP file and extract it.

---

### Step 2: Open the Project Folder

```bash
cd Client-Server-Banking-System
```

---

### Step 3: Install Dependencies

If the project contains a `requirements.txt` file, run:

```bash
pip install -r requirements.txt
```

If the project uses only Python standard libraries, no additional package installation is required.

---

### Step 4: Start the Server

Open a terminal in the project folder and run:

```bash
python server_with_gui.py
```

If the file is inside a server folder:

```bash
python server/server_with_gui.py
```

The server should start listening for client connections.

---

### Step 5: Start the Client

Open a second terminal and run:

```bash
python client_with_gui.py
```

If the file is inside a client folder:

```bash
python client/client_with_gui.py
```

The client interface should open.

---

### Step 6: Register or Log In

Use the client application to:

1. Create a new account, if registration is available.
2. Log in using the registered credentials.
3. Access the banking interface.
4. Perform the available operations.

---

### Step 7: Test Multiple Clients

Open additional terminals and run the client again:

```bash
python client_with_gui.py
```

Connect multiple clients to the same server and test concurrent communication.

---

## 🖼️ Screenshots

Create a folder:

```text
screenshots/
```

Add screenshots with meaningful names:

```text
screenshots/
├── 01-client-login.png
├── 02-registration.png
├── 03-banking-dashboard.png
├── 04-account-balance.png
├── 05-transaction-history.png
└── 06-server-monitor.png
```

Add the screenshots to the README:

```md
## 🔐 Client Login

![Client Login](screenshots/01-client-login.png)

## 🏦 Banking Dashboard

![Banking Dashboard](screenshots/03-banking-dashboard.png)

## 📊 Transaction History

![Transaction History](screenshots/05-transaction-history.png)

## 🖥️ Server Monitor

![Server Monitor](screenshots/06-server-monitor.png)
```

---

## 🌐 Network Communication

The system uses TCP sockets for reliable client–server communication.

The communication flow is:

```text
1. Client starts.
          ↓
2. Client connects to the server.
          ↓
3. Server accepts the connection.
          ↓
4. Client sends a request.
          ↓
5. Server processes the request.
          ↓
6. Server sends a response.
          ↓
7. Client displays the result.
```

---

## 📡 Network Packet Analysis

The project includes network capture files that can be opened using Wireshark.

Place packet capture files inside:

```text
network-captures/
```

Example:

```text
network-captures/
├── client-server-communication.pcapng
└── banking-traffic.pcapng
```

To analyze the traffic:

1. Open Wireshark.
2. Select **File → Open**.
3. Select the `.pcapng` file.
4. Apply filters such as:

```text
tcp
```

or:

```text
tcp.port == YOUR_SERVER_PORT
```

You can observe:

* TCP connection establishment
* Client requests
* Server responses
* Data transfer
* TCP packets
* Connection termination

> Do not upload packet captures containing real passwords, private information, or sensitive personal data.

---

## 🧠 Concepts Demonstrated

This project demonstrates:

* Python programming
* TCP socket programming
* Client–server architecture
* Computer networking
* Network communication
* Multithreading
* Concurrent client handling
* GUI development using Tkinter
* Request–response communication
* Server-side processing
* Network packet analysis using Wireshark

---

## 🔮 Future Improvements

Possible future improvements include:

* Password hashing
* Encrypted communication
* Secure authentication
* Database integration
* Account-to-account transfers
* Transaction receipts
* Account statements
* Admin dashboard
* Server logging
* Error handling improvements
* REST API integration
* Secure socket communication using SSL/TLS

---

## 🎥 Demo Video

Add a demonstration video after uploading it to YouTube, Google Drive, or another platform.

```md
## 🎥 Project Demo

[Watch the Client–Server Banking System Demo](ADD-YOUR-LINK-HERE)
```

Replace `ADD-YOUR-LINK-HERE` with the actual video link.

---

## 👨‍💻 Author

**Abdullah Ramzan**

Computer Science Student | Software Developer

---

## 📄 License

This project is available for educational and learning purposes.

You may add the MIT License if you want to allow others to use, modify, and distribute the project with appropriate attribution.
