# 🚀 Basic Network Sniffer | Python Cybersecurity Project

<p align="center">
  **Real-Time Network Packet Monitoring and Analysis Using Python**
</p>

## 📌 Project Overview

The **Basic Network Sniffer** is a Python-based cybersecurity project developed to capture, monitor, and analyze network packet metadata in real time.

Built using the Scapy library, this project helps understand how data travels across networks by identifying source and destination IP addresses, detecting network protocols, monitoring packet sizes, and displaying packet timestamps.

The project provides practical exposure to network communication, packet analysis, and fundamental cybersecurity concepts.

## 🎯 Project Objectives

- Understand how network traffic flows between devices.
- Capture and analyze network packets.
- Identify source and destination IP addresses.
- Recognize commonly used network protocols.
- Monitor packet sizes and timestamps.
- Develop practical knowledge of network security fundamentals.

## ✨ Key Features

- **Real-Time Packet Capture:** Monitor authorized network traffic.
- **IP Address Identification:** Display source and destination IP addresses.
- **Protocol Detection:** Identify TCP, UDP, ICMP and other IP traffic.
- **Packet Size Analysis:** Display the size of captured packets.
- **Timestamp Monitoring:** Record the time of packet analysis.
- **Live Console Output:** Display packet information instantly.
- **Keyboard Interruption:** Stop packet monitoring using CTRL + C.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Scapy | Network packet capturing and analysis |
| Npcap | Windows packet capture support |
| VS Code | Development environment |

## 📂 Project Structure

```text
CodeAlpha_Basic_Network_Sniffer/
│
├── network_sniffer.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── venv/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Directory

```bash
cd CodeAlpha_Basic_Network_Sniffer
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python network_sniffer.py
```

**Note:** Windows users may need Npcap and an appropriately privileged terminal for packet capture.

## 📊 Sample Output

```text
=============================================
          BASIC NETWORK SNIFFER
=============================================

Packet Number: 180
Time: 2026-12-23 23:35:52
Source IP: 10.182.57.25
Destination IP: 149.88.31.112
Protocol: UDP
Packet Size: 75 bytes

=============================================
```

*Sample output from a successful project execution.*

## 🧠 Concepts Learned

- Network packet analysis
- TCP/IP communication
- UDP and ICMP protocols
- IP addressing
- Packet capture techniques
- Python library integration
- Cybersecurity fundamentals

## 🔮 Future Enhancements

- Graphical User Interface (GUI)
- Network traffic statistics dashboard
- Protocol-wise packet visualization
- Packet capture filtering
- Exporting packet metadata into CSV reports
- Network traffic monitoring charts

## 🔐 Ethical and Security Considerations

This project is intended strictly for educational purposes and authorized network monitoring.

- Monitor only networks you own or have explicit permission to inspect.
- Avoid collecting sensitive communication content.
- Respect privacy and applicable cybersecurity laws.
- Use packet analysis responsibly.

## 👨‍💻 Author

**Vishal Umarani**

Python Developer | Aspiring Full Stack Developer | Cybersecurity Enthusiast

## 🏆 Internship Project

**Organization:** CodeAlpha

**Task:** Task 1 – Basic Network Sniffer

**Domain:** Cybersecurity / Python Development

---

<p align="center">
  ⭐ If you find this project interesting, consider giving the repository a star!
</p>

**Learning Today, Building Tomorrow! 🚀**
