import paramiko
import os
import io

EC2_HOST = os.environ["EC2_HOST"]
EC2_USER = "ubuntu"
PRIVATE_KEY = os.environ["EC2_SSH_KEY"]

# Convert string key to file-like object
key_file = io.StringIO(PRIVATE_KEY)

# Load private key correctly
key = paramiko.RSAKey.from_private_key(key_file)

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh.connect(
    hostname=EC2_HOST,
    username=EC2_USER,
    pkey=key,
    timeout=30
)

commands = [
    "docker pull sky91win/project1:latest",
    "docker stop project1 || true",
    "docker rm project1 || true",
    "docker run -d --name project1 -p 80:5000 sky91win/project1:latest"
]

for cmd in commands:
    print(f"Running: {cmd}")
    stdin, stdout, stderr = ssh.exec_command(cmd)
    print(stdout.read().decode())
    print(stderr.read().decode())

ssh.close()
