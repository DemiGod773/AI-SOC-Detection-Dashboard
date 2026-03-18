import random
import time

ips = [f"192.168.1.{i}" for i in range(1,20)]

def generate_logs():
    while True:
        with open("access_log.txt", "a") as f:
            ip = random.choice(ips)

            if random.random() < 0.3:
                for _ in range(random.randint(20,50)):
                    f.write(f"{ip} - - [time] \"GET /login HTTP/1.1\" 401 500\n")
            else:
                f.write(f"{ip} - - [time] \"GET /home HTTP/1.1\" 200 200\n")

        time.sleep(1)

if __name__ == "__main__":
    generate_logs()