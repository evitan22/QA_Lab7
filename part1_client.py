import subprocess
import parser

server_ip = "127.0.0.1"


def client(ip: str) -> tuple[str, str]:
    cmd = ["iperf3", "-c", ip, "-i", "1", "-t", "5", "-f", "m"]
    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    stdout, stderr = process.communicate()
    return stdout, stderr


if __name__ == "__main__":
    result, error = client(server_ip)
    if error:
        print("Помилка підключення клієнта:")
        print(error.strip())
    else:
        result_list = parser.parser(result)
        print(f"Отримано інтервалів: {len(result_list)}")
        for value in result_list:
            if value['Transfer'] > 2 and value['Bitrate'] > 20:
                print(value)
