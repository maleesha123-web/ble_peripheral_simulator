# BLE Peripheral Simulator

An ethical Bluetooth Low Energy (BLE) peripheral simulator for Windows that allows you to create multiple virtual BLE devices for testing purposes with your own devices.

## ⚠️ Important Notice

This tool is designed for **ethical testing purposes only** with devices you own or have explicit permission to test. Do not use this to deceive or collect information from devices without consent.

## Features

- Creates multiple virtual BLE peripheral devices
- Simulates common device types (phones, earbuds, speakers, tablets)
- Allows read/write operations from connected devices
- TCP-based communication protocol for testing
- Interactive command-line interface
- Device information logging and monitoring

## Requirements

- Windows 10/11
- Python 3.7+
- pywin32 library

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Starting the BLE Simulator

1. Run the main simulator:
   ```bash
   python ble_peripheral_simulator.py
   ```

2. The simulator will create several default devices:
   - iPhone 12 (Smartphone)
   - AirPods Pro (Earbuds)
   - Samsung Buds (Earbuds)
   - JBL Speaker (Speaker)
   - iPad (Tablet)

### Simulator Commands

Once running, you can use these commands:

- `list` - Show all registered devices and their status
- `add <name> <type>` - Add a new virtual device
- `quit` - Exit the simulator

### Testing with Android Companion App

1. In a separate terminal, run the Android tester:
   ```bash
   python android_ble_tester.py
   ```

2. Use these commands to interact with devices:
   - `scan` - Scan for available BLE devices
   - `connect <device_name>` - Connect to a specific device
   - `read <device_name>` - Read data from connected device
   - `write <device_name> <data>` - Send data to device
   - `info <device_name>` - Get device information
   - `disconnect <device_name>` - Disconnect from device
   - `list` - Show connected devices
   - `quit` - Exit tester

## How It Works

### BLE Simulation
The simulator creates virtual BLE peripherals that:
- Generate unique service UUIDs
- Simulate RSSI (signal strength) values
- Handle connection requests
- Support read/write operations
- Maintain connection state

### Communication Protocol
The system uses TCP sockets (localhost:8888) to simulate BLE communication:

1. **Device Discovery**: Broadcasts available devices with metadata
2. **Connection**: Establishes virtual BLE connections
3. **Data Exchange**: Supports bidirectional data transfer
4. **Device Information**: Provides detailed device characteristics

## Example Session

### Terminal 1 (Simulator):
```
$ python ble_peripheral_simulator.py
Added device: iPhone 12 (Smartphone) - UUID: a1b2c3d4-e5f6-7890-1234-567890abcdef
Added device: AirPods Pro (Earbuds) - UUID: b2c3d4e5-f6g7-8901-2345-67890abcdef1
...
BLE Peripheral Simulator started!
Devices are now advertising and discoverable.
TCP server listening on localhost:8888

> list
Registered BLE Devices:
--------------------------------------------------
1. iPhone 12 (Smartphone)
   UUID: a1b2c3d4-e5f6-7890-1234-567890abcdef
   RSSI: -48 dBm
   Status: Advertising
```

### Terminal 2 (Tester):
```
$ python android_ble_tester.py
Connected to BLE simulator at localhost:8888

android-ble> scan
Found 5 BLE devices:
------------------------------------------------------------
1. iPhone 12 (Smartphone)
   UUID: a1b2c3d4-e5f6-7890-1234-567890abcdef
   Signal: -48 dBm

android-ble> connect iPhone 12
Successfully connected to iPhone 12

android-ble> read iPhone 12
Data from iPhone 12: Hello from iPhone 12

android-ble> write iPhone 12 Test message
Data sent to iPhone 12: Test message
```

## Testing with Real Devices

To test with actual mobile devices:

1. **BLE Scanner Apps**: Use apps like "LightBlue" (iOS) or "nRF Connect" (Android)
2. **Device Discovery**: The virtual devices should appear in scan results
3. **Connection**: Connect to test basic BLE functionality
4. **Data Exchange**: Test read/write operations through the app

**Note**: The current implementation uses TCP simulation. For real BLE advertising, additional Windows BLE APIs would be required.

## Security Considerations

- Only use with devices you own or have permission to test
- Run in isolated network environments for testing
- Monitor all connections and data exchanges
- Implement proper authentication in production scenarios

## Limitations

- Simulates BLE behavior rather than actual radio communication
- Limited to TCP-based connections for demonstration
- Windows-specific implementation
- Requires administrative privileges for some BLE operations

## Troubleshooting

### Common Issues:

1. **"Failed to start TCP server"**
   - Check if port 8888 is already in use
   - Run as administrator if needed

2. **"Failed to connect to simulator"**
   - Ensure the simulator is running first
   - Check firewall settings

3. **"No devices found"**
   - Verify the simulator is advertising
   - Check network connectivity

## Legal and Ethical Use

This tool is provided for:
- Educational purposes
- Legitimate security testing
- Development and debugging
- Research with proper authorization

**Do not use for:**
- Unauthorized device access
- Privacy violations
- Malicious activities
- Deceptive practices

## License

This project is for educational and ethical testing purposes only. Users are responsible for compliance with all applicable laws and regulations.

## Contributing

Contributions are welcome for:
- Bug fixes
- Educational enhancements
- Security improvements
- Documentation updates

Please ensure all contributions maintain the ethical focus of this project.
