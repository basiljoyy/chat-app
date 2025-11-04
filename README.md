# Distributed Chat Application with Clock Synchronization

This project is a Python-based **client-server chat system** that supports multiple clients, real-time messaging, GUI chat windows, and **clock synchronization using Cristian’s Algorithm**. The system uses **TCP sockets** for communication and **threading** for concurrency. The client interface is implemented using **Tkinter**.

## Project Structure
```
|-- server.py
|-- client.py
|-- README.md
|-- technical report
```

## Features
- Multi-client chat system
- Real-time messaging via TCP sockets
- Threaded server to handle multiple users concurrently
- GUI client built using Tkinter
- **Cristian’s Algorithm** for clock synchronization
- Graceful shutdown handling

## How to Run

### Start the Server
```bash
python3 server.py
```

### Start a Client
```bash
python3 client.py
```

## Clock Synchronization (Cristian’s Algorithm)
1. Client requests server time.
2. Server sends current system time.
3. Client adjusts its own clock using:
```
Offset = ServerTime - (ClientSendTime + RTT/2)
```

## Threading Model
| Component | Description |
|----------|-------------|
| Server Accept Thread | Handles new connections. |
| Client Handler Thread | Manages individual client communication. |
| Client GUI Thread | Runs Tkinter UI loop. |
| Client Listener Thread | Receives broadcasted messages in background. |

## Communication Flow
- Server listens on TCP port.
- Clients connect and messages are broadcast to all connected clients.

## Author
**Name:** Basil Joy  
**GitHub:** https://github.com/basiljoyy
