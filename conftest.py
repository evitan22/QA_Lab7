import time
import subprocess
import paramiko
import pytest

SERVER_IP = "127.0.0.1"
USERNAME = "Evitaniar"


@pytest.fixture(scope="function")
def server():
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    error_serv = ""
    try:
        ssh.connect(hostname=SERVER_IP, username=USERNAME, look_for_keys=True, timeout=5)
        _, _, stderr = ssh.exec_command("nohup iperf3 -s >/dev/null 2>&1 &")
        time.sleep(0.5)
    except Exception as exc:
        error_serv = str(exc)

    yield error_serv

    try:
        ssh.exec_command("pkill iperf3")
        time.sleep(0.2)
    finally:
        ssh.close()


@pytest.fixture(scope="function")
def client(server):
    cmd = ["iperf3", "-c", SERVER_IP, "-i", "1", "-t", "5", "-f", "m"]
    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    stdout, stderr = process.communicate()
    return stdout, stderr, server
