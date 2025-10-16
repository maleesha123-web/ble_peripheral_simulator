import socket
import time
import json

class AndroidBLETester:
    """
    Companion app to test BLE connections to the simulator.
    This simulates an Android device connecting to the BLE peripherals.
    """
    
    def __init__(self, server_host='localhost', server_port=8888):
        self.server_host = server_host
        self.server_port = server_port
        self.socket = None
        self.connected_devices = []
        
    def connect_to_simulator(self):
        """Connect to the BLE simulator"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((self.server_host, self.server_port))
            print(f"Connected to BLE simulator at {self.server_host}:{self.server_port}")
            return True
        except Exception as e:
            print(f"Failed to connect to simulator: {e}")
            return False
            
    def scan_devices(self):
        """Scan for available BLE devices"""
        if not self.socket:
            print("Not connected to simulator!")
            return []
            
        try:
            # Receive device list
            data = self.socket.recv(4096).decode()
            if data.startswith("BLE_DEVICES:"):
                device_data = data.split(":", 1)[1].strip()
                devices = []
                
                if device_data:
                    for device_info in device_data.split(";"):
                        parts = device_info.split("|")
                        if len(parts) >= 4:
                            device = {
                                'name': parts[0],
                                'type': parts[1],
                                'uuid': parts[2],
                                'rssi': int(parts[3])
                            }
                            devices.append(device)
                
                print(f"\nFound {len(devices)} BLE devices:")
                print("-" * 60)
                for i, device in enumerate(devices, 1):
                    print(f"{i}. {device['name']} ({device['type']})")
                    print(f"   UUID: {device['uuid']}")
                    print(f"   Signal: {device['rssi']} dBm")
                    print()
                    
                return devices
                
        except Exception as e:
            print(f"Error scanning devices: {e}")
            
        return []
        
    def connect_to_device(self, device_name):
        """Connect to a specific BLE device"""
        if not self.socket:
            print("Not connected to simulator!")
            return False
            
        try:
            command = f"CONNECT:{device_name}"
            self.socket.send(command.encode())
            
            response = self.socket.recv(1024).decode()
            if response.startswith("CONNECTED:"):
                print(f"Successfully connected to {device_name}")
                if device_name not in self.connected_devices:
                    self.connected_devices.append(device_name)
                return True
            else:
                print(f"Failed to connect to {device_name}")
                return False
                
        except Exception as e:
            print(f"Error connecting to device: {e}")
            return False
            
    def read_from_device(self, device_name):
        """Read data from a connected device"""
        if device_name not in self.connected_devices:
            print(f"Not connected to {device_name}")
            return None
            
        try:
            command = f"READ:{device_name}"
            self.socket.send(command.encode())
            
            response = self.socket.recv(1024).decode()
            if response.startswith("DATA:"):
                data = response.split("|", 1)[1].strip()
                print(f"Data from {device_name}: {data}")
                return data
            else:
                print(f"No data received from {device_name}")
                return None
                
        except Exception as e:
            print(f"Error reading from device: {e}")
            return None
            
    def write_to_device(self, device_name, data):
        """Write data to a connected device"""
        if device_name not in self.connected_devices:
            print(f"Not connected to {device_name}")
            return False
            
        try:
            command = f"WRITE:{device_name}:{data}"
            self.socket.send(command.encode())
            
            response = self.socket.recv(1024).decode()
            if response.startswith("WRITE_OK:"):
                print(f"Data sent to {device_name}: {data}")
                return True
            else:
                print(f"Failed to send data to {device_name}")
                return False
                
        except Exception as e:
            print(f"Error writing to device: {e}")
            return False
            
    def get_device_info(self, device_name):
        """Get detailed device information"""
        print(f"\nDevice Information for {device_name}:")
        print("-" * 40)
        
        # Simulate getting device info
        device_info = {
            'name': device_name,
            'connected': device_name in self.connected_devices,
            'services': ['Generic Access', 'Device Information'],
            'manufacturer': 'Simulated Device',
            'model': 'Test Model',
            'battery_level': 85
        }
        
        for key, value in device_info.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
        print()
        
        return device_info
        
    def disconnect_from_device(self, device_name):
        """Disconnect from a device"""
        if device_name in self.connected_devices:
            self.connected_devices.remove(device_name)
            print(f"Disconnected from {device_name}")
            
    def close(self):
        """Close connection to simulator"""
        if self.socket:
            self.socket.close()
            self.socket = None
            print("Disconnected from BLE simulator")

def main():
    tester = AndroidBLETester()
    
    print("Android BLE Tester")
    print("==================")
    print("This simulates an Android device connecting to BLE peripherals.")
    print()
    
    if not tester.connect_to_simulator():
        print("Make sure the BLE simulator is running first!")
        return
        
    try:
        while True:
            print("\nCommands:")
            print("1. scan - Scan for BLE devices")
            print("2. connect <device_name> - Connect to a device")
            print("3. read <device_name> - Read data from device")
            print("4. write <device_name> <data> - Write data to device")
            print("5. info <device_name> - Get device information")
            print("6. disconnect <device_name> - Disconnect from device")
            print("7. list - List connected devices")
            print("8. quit - Exit")
            print()
            
            command = input("android-ble> ").strip()
            
            if command == 'quit':
                break
            elif command == 'scan':
                tester.scan_devices()
            elif command == 'list':
                if tester.connected_devices:
                    print("Connected devices:", ", ".join(tester.connected_devices))
                else:
                    print("No connected devices")
            elif command.startswith('connect '):
                device_name = command.split(' ', 1)[1]
                tester.connect_to_device(device_name)
            elif command.startswith('read '):
                device_name = command.split(' ', 1)[1]
                tester.read_from_device(device_name)
            elif command.startswith('write '):
                parts = command.split(' ', 2)
                if len(parts) >= 3:
                    device_name, data = parts[1], parts[2]
                    tester.write_to_device(device_name, data)
                else:
                    print("Usage: write <device_name> <data>")
            elif command.startswith('info '):
                device_name = command.split(' ', 1)[1]
                tester.get_device_info(device_name)
            elif command.startswith('disconnect '):
                device_name = command.split(' ', 1)[1]
                tester.disconnect_from_device(device_name)
            else:
                print("Unknown command")
                
    except KeyboardInterrupt:
        pass
    finally:
        tester.close()

if __name__ == "__main__":
    main()
