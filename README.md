# 🛰 Raspberry Pi Pico W – UART Transmit using MicroPython

This project demonstrates **UART transmission** from the Raspberry Pi Pico W using **MicroPython**.  
The Pico sends the string `"Hello"` every 2 seconds through UART0 (GPIO0).

---

## 🧰 Requirements
- Raspberry Pi Pico W  
- MicroPython firmware  
- Thonny IDE / PuTTY / RealTerm  
- USB-to-TTL Converter (if connecting to PC)

---

## ⚙️ Pin Configuration
| Function | Pico Pin | Description |
|-----------|-----------|-------------|
| UART0 TX | GPIO0 | Transmit Data |
| UART0 RX | GPIO1 | Receive Data (optional) |
| GND | GND | Common Ground |

---

## 🚀 How to Use
1. Connect Pico W via USB  
2. Open **Thonny IDE**  
3. Select Interpreter → *MicroPython (Raspberry Pi Pico)*  
4. Copy the code into `main.py`  
5. Run it — open your serial terminal at **115200 baud**  
6. You’ll see `"Hello"` printed every 2 seconds  

---

## 🧩 Code Logic
- `UART(0)` initializes the default UART interface.  
- `serial.write('Hello')` sends data as bytes.  
- `time.sleep(2)` introduces a 2-second delay between messages.

---

## 🔧 Project Ideas
- Send sensor readings (temperature, vibration, etc.) instead of static text.  
- Combine with an HC-05 Bluetooth module for wireless data transmission.  
- Implement bidirectional communication with another Pico board.
