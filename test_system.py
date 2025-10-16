#!/usr/bin/env python3
"""
Quick test script to verify the BLE simulator system works correctly.
This script tests both the simulator and tester components.
"""

import subprocess
import time
import threading
import socket
import sys

def test_simulator_startup():
    """Test that the simulator starts correctly"""
    print("Testing BLE Simulator startup...")
    
    # Import the simulator class
    from ble_peripheral_simulator import BLEPeripheralSimulator
    
    simulator = BLEPeripheralSimulator()
    simulator.add_device("Test Device", "TestType")
    
    # Start in a separate thread
    simulator.running = True
    thread = threading.Thread(target=simulator._advertising_loop)
    thread.daemon = True
    thread.start()
    
    # Check if devices were added
    if len(simulator.devices) > 0:
        print("✓ Simulator can create devices")
    else:
        print("✗ Failed to create devices")
        return False
    
    # Stop simulator
    simulator.stop()
    print("✓ Simulator startup test passed")
    return True

def test_tcp_connection():
    """Test TCP connection functionality"""
    print("\nTesting TCP connection...")
    
    from ble_peripheral_simulator import BLEPeripheralSimulator
    
    simulator = BLEPeripheralSimulator()
    simulator.add_device("Test Device", "TestType")
    
    # Start simulator in thread
    simulator_thread = threading.Thread(target=simulator.start_advertising)
    simulator_thread.daemon = True
    simulator_thread.start()
    
    # Wait for server to start
    time.sleep(1)
    
    # Test connection
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect(('localhost', 8888))
        
        # Try to receive device list
        data = client.recv(4096).decode()
        if "BLE_DEVICES:" in data:
            print("✓ TCP connection successful")
            print(f"  Received: {data.strip()}")
        else:
            print("✗ Invalid data received")
            return False
            
        client.close()
        
    except Exception as e:
        print(f"✗ TCP connection failed: {e}")
        return False
    finally:
        simulator.stop()
    
    print("✓ TCP connection test passed")
    return True

def test_android_tester():
    """Test Android tester functionality"""
    print("\nTesting Android BLE Tester...")
    
    from android_ble_tester import AndroidBLETester
    
    # Test class instantiation
    tester = AndroidBLETester()
    
    if hasattr(tester, 'connect_to_simulator'):
        print("✓ Android tester class created successfully")
    else:
        print("✗ Android tester class missing methods")
        return False
    
    print("✓ Android tester test passed")
    return True

def main():
    """Run all tests"""
    print("BLE Peripheral Simulator - System Test")
    print("=" * 50)
    
    tests = [
        test_simulator_startup,
        test_android_tester,
        test_tcp_connection,
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"✗ Test failed with error: {e}")
    
    print(f"\nTest Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The BLE simulator system is working correctly.")
        print("\nNext steps:")
        print("1. Run: python ble_peripheral_simulator.py")
        print("2. In another terminal: python android_ble_tester.py")
        print("3. Use BLE scanner apps on your phone to discover devices")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
