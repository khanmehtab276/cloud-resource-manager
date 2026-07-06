from ec2 import EC2

web_server = EC2("EC2", "MyWebServer", "i-0abcd1234efgh5678", "ap-south-1", "Stopped", "t3.micro")
web_server.stop()
web_server.reboot()
web_server.start()
web_server.start()
web_server.reboot()
web_server.stop()

if __name__ == "__main__":
    print(f"Resource Name: {web_server.resource_name}")
    print(f"Tag: {web_server.tag}")
    print(f"Resource ID: {web_server.resource_id}")
    print(f"Region: {web_server.region}")
    print(f"State: {web_server.state}")
    print(f"Instance Type: {web_server.instance_type}")