from netmiko import Netmiko
from jinja2 import Environment, FileSystemLoader
import yaml

device = {
 "device_type": "cisco_ios",
 "ip": "192.168.1.101",
 "username": "student",
 "password": "Meilab123",
 "port": "22",
}

with open("data.yml") as file:
    data = yaml.safe_load(file)

env = Environment(
    loader=FileSystemLoader('.')
)

template = env.get_template("base_config.j2")

config = template.render(data)

print(config)

config_commands = config.splitlines()

net_connect = Netmiko(**device)

output = net_connect.send_config_set(
    config_commands
)

print(output)

net_connect.disconnect()
