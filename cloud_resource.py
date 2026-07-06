class CloudResource:
    def __init__(self,resource_name, tag, resource_id, region):
        self._resource_name = resource_name
        self._tags = [{"key": "Name", "value": tag}]
        self._resource_id = resource_id
        self._region = region
    
    @property
    def resource_name(self):
        return self._resource_name

    @property
    def tag(self):
        return self._tags[0]["value"] 

    @property
    def resource_id(self):
        return self._resource_id
    
    @property
    def region(self):
        return self._region

if __name__ == "__main__":
    aws = CloudResource("EC2", "Environment: Development", "i-0abcd1234efgh5678", "ap-south-1")
    print(f"Resource Name: {aws.resource_name}")
    print(f"{aws.tag}")
    print(f"Resource ID: {aws.resource_id}")
    print(f"Region: {aws.region}")
