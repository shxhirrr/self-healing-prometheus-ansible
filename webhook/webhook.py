from flask import Flask, request
import os
import subprocess

app = Flask(__name__)

@app.route('/', methods=['POST'])
def alert():
    data = request.json
    print("Received alert:", data)
    # Run Ansible playbook to restart NGINX
    os.system("ansible-playbook /playbooks/restart_nginx.yml")
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
