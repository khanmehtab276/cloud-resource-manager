from cloud_resource import CloudResource

class EC2(CloudResource):
    def __init__(self, resource_name, tag, resource_id, region, state="Stopped", instance_type="NONE"):
        super().__init__(resource_name, tag, resource_id, region)
        self._instance_type = instance_type
        self._state = state

    @property
    def instance_type(self):
        return self._instance_type
    
    @property
    def state(self):
        return self._state

    def start(self):
        if self._state == "Stopped":
            self._state = "Running"
            print(f"EC2 instance '{self.tag}' started.")
        else:
            print(f"EC2 instance '{self.tag}' is already running.")

    def stop(self):
        if self._state == "Running":
            self._state = "Stopped"
            print(f"EC2 instance '{self.tag}' stopped.")
        else:
            print(f"EC2 instance '{self.tag}' is not running.")

    def reboot(self):
        if self._state == "Running":
            self._state = "Stopped"
            print(f"EC2 instance '{self.tag}' rebooting.")
            self._state = "Running"
            print(f"EC2 instance '{self.tag}' restarted.")
        else:
            print(f"EC2 instance '{self.tag}' is not running. Cannot reboot.")

if __name__ == "__main__":
    ec2 = EC2("EC2", "MyWebServer", "i-0abcd1234efgh5678", "ap-south-1", "Stopped", "t3.micro")
    print(f"Resource Name: {ec2.resource_name}")
    print(f"Tag: {ec2.tag}")
    print(f"Resource ID: {ec2.resource_id}")
    print(f"Region: {ec2.region}")
    print(f"Instance State: {ec2.state}")
    print(f"Instance ID: {ec2.instance_type}")