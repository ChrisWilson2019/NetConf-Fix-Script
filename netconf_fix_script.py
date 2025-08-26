from netmiko import ConnectHandler
import getpass

# Prompt user for device information
host = input("Enter device IP address: ")
username = input("Enter username: ")
password = getpass.getpass("Enter password: ")
secret = getpass.getpass("Enter enable password (if any, else press Enter): ")

# Configuration commands to run
config_commands = [
    'no netconf-yang',
    'netconf-yang'
]

# Define the device dictionary
device = {
    'device_type': 'cisco_ios',  # adjust if your device type is different
    'host': host,
    'username': username,
    'password': password,
    'secret': secret
}

def main():
    # Connect to the device
    net_connect = ConnectHandler(**device)
    
    # Enter enable mode if a secret was provided
    if secret:
        net_connect.enable()
    
    # Enter config mode and send commands
    output = net_connect.send_config_set(config_commands)
    print(f"\nConfiguration Output:\n{output}\n")
    
    # Save configuration
    save_output = net_connect.save_config()
    print(f"Save Output:\n{save_output}\n")
    
    # Close connection
    net_connect.disconnect()
    print("Commands executed and configuration saved successfully.")

if __name__ == "__main__":
    main()

