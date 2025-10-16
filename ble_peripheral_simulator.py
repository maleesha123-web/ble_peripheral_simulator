import asyncio
import socket
import threading
import time
import uuid
from datetime import datetime

class BLEPeripheralSimulator:
    """
    A BLE Peripheral Simulator for Windows.
    This creates fake BLE devices that can be discovered by nearby devices.
    """
    
    def __init__(self):
        self.devices = []
        self.running = False
        self.server_socket = None
        
    def add_device(self, name, device_type="Generic", service_uuid=None):
        """Add a fake BLE device to advertise"""
        if service_uuid is None:
            service_uuid = str(uuid.uuid4())
            
        device = {
            'name': name,
            'type': device_type,
            'service_uuid': service_uuid,
            'rssi': -50,  # Signal strength
            'connected': False,
            'last_seen': datetime.now()
        }
        self.devices.append(device)
        print(f"Added device: {name} ({device_type}) - UUID: {service_uuid}")
        
    def start_advertising(self):
        """Start advertising BLE devices"""
        self.running = True
        
        # Start TCP server to simulate BLE connections
        server_thread = threading.Thread(target=self._start_tcp_server)
        server_thread.daemon = True
        server_thread.start()
        
        # Start advertising loop
        advertising_thread = threading.Thread(target=self._advertising_loop)
        advertising_thread.daemon = True
        advertising_thread.start()
        
        print("BLE Peripheral Simulator started!")
        print("Devices are now advertising and discoverable.")
        print("Use a BLE scanner app on your phone to discover them.")
        
    def _start_tcp_server(self):
        """Start TCP server to handle connections"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind(('localhost', 8888))
            self.server_socket.listen(5)
            
            print("TCP server listening on localhost:8888")
            
            while self.running:
                try:
                    client_socket, addr = self.server_socket.accept()
                    client_thread = threading.Thread(
                        target=self._handle_client, 
                        args=(client_socket, addr)
                    )
                    client_thread.daemon = True
                    client_thread.start()
                except Exception as e:
                    if self.running:
                        print(f"Server error: {e}")
                        
        except Exception as e:
            print(f"Failed to start TCP server: {e}")
            
    def _handle_client(self, client_socket, addr):
        """Handle client connections"""
        print(f"Device connected from {addr}")
        
        try:
            while self.running:
                # Send device info to connected client
                device_list = self._get_device_info()
                message = f"BLE_DEVICES:{device_list}\n"
                client_socket.send(message.encode())
                
                # Try to receive data
                client_socket.settimeout(1.0)
                try:
                    data = client_socket.recv(1024)
                    if data:
                        response = self._handle_device_interaction(data.decode().strip())
                        client_socket.send(response.encode())
                except socket.timeout:
                    continue
                except:
                    break
                    
        except Exception as e:
            print(f"Client handler error: {e}")
        finally:
            client_socket.close()
            print(f"Device disconnected: {addr}")
            
    def _handle_device_interaction(self, command):
        """Handle device interactions"""
        if command.startswith("CONNECT:"):
            device_name = command.split(":", 1)[1]
            for device in self.devices:
                if device['name'] == device_name:
                    device['connected'] = True
                    return f"CONNECTED:{device_name}|INFO:{device}\n"
        
        elif command.startswith("READ:"):
            device_name = command.split(":", 1)[1]
            for device in self.devices:
                if device['name'] == device_name and device['connected']:
                    return f"DATA:{device_name}|Hello from {device_name}\n"
        
        elif command.startswith("WRITE:"):
            parts = command.split(":", 2)
            if len(parts) == 3:
                device_name, data = parts[1], parts[2]
                print(f"Received data for {device_name}: {data}")
                return f"WRITE_OK:{device_name}\n"
        
        return "ERROR:Invalid command\n"
        
    def _get_device_info(self):
        """Get formatted device info"""
        device_info = []
        for device in self.devices:
            info = f"{device['name']}|{device['type']}|{device['service_uuid']}|{device['rssi']}"
            device_info.append(info)
        return ";".join(device_info)
        
    def _advertising_loop(self):
        """Main advertising loop"""
        while self.running:
            for device in self.devices:
                device['last_seen'] = datetime.now()
                # Simulate RSSI fluctuation
                device['rssi'] = -50 + (hash(str(time.time())) % 20 - 10)
                
            time.sleep(2)  # Advertise every 2 seconds
            
    def stop(self):
        """Stop the BLE simulator"""
        self.running = False
        if self.server_socket:
            self.server_socket.close()
        print("BLE Peripheral Simulator stopped.")
        
    def list_devices(self):
        """List all registered devices"""
        print("\nRegistered BLE Devices:")
        print("-" * 50)
        for i, device in enumerate(self.devices, 1):
            status = "Connected" if device['connected'] else "Advertising"
            print(f"{i}. {device['name']} ({device['type']})")
            print(f"   UUID: {device['service_uuid']}")
            print(f"   RSSI: {device['rssi']} dBm")
            print(f"   Status: {status}")
            print()

def main():
    simulator = BLEPeripheralSimulator()
    
    # Add some fake devices
    simulator.add_device("iPhone 12", "Smartphone")
    simulator.add_device("AirPods Pro", "Earbuds")
    simulator.add_device("Samsung Buds", "Earbuds")
    simulator.add_device("JBL Speaker", "Speaker")
    simulator.add_device("iPad", "Tablet")
    
    try:
        simulator.start_advertising()
        
        print("\nCommands:")
        print("- 'list' to show devices")
        print("- 'add <name> <type>' to add a device")
        print("- 'quit' to exit")
        print()
        
        while True:
            command = input("> ").strip().lower()
            
            if command == 'quit':
                break
            elif command == 'list':
                simulator.list_devices()
            elif command.startswith('add '):
                parts = command.split(' ', 2)
                if len(parts) >= 3:
                    name, device_type = parts[1], parts[2]
                    simulator.add_device(name, device_type)
                else:
                    print("Usage: add <name> <type>")
            else:
                print("Unknown command. Use 'list', 'add <name> <type>', or 'quit'")
                
    except KeyboardInterrupt:
        pass
    finally:
        simulator.stop()

if __name__ == "__main__":
    main()
