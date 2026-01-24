import subprocess

IMAGE_NAME= "sky91win/project1"
TAG = "latest"

def create_dockerfile():
   dockerfile_contents= """
    
   FROM python:3.9-slim
   WORKDIR /app
   COPY . /app
   RUN pip install flask
   EXPOSE 5000
   CMD ["python", "app.py"]
   """
   with open("Dockerfile", "w") as f:
    f.write(dockerfile_contents)
    print("Dockerfile creared successfully")
   

def build_image():
   cmd = ["docker", "build", "-t", f"{IMAGE_NAME}:{TAG}","."]
   subprocess.run(cmd)
   print("Build successfully")

def run():
  cmd = ["docker", "run", "-d", "--name", "projec1", f"{IMAGE_NAME}:{TAG}"]
  subprocess.run(cmd)
  print("container running")

def push():
  cmd = ["docker", "push", f"{IMAGE_NAME}:{TAG}"]
  subprocess.run(cmd)
  print("image pushed to docker hub")

create_dockerfile()
build_image()
run()
push()

 
       
  
