import pandas as pd

last_position = 0

def parse_logs():
    global last_position
    logs = []

    try:
        with open("access_log.txt", "r") as file:
            file.seek(last_position)
            lines = file.readlines()
            last_position = file.tell()

            for line in lines:
                parts = line.split()

                if len(parts) > 8:
                    ip = parts[0]

                    try:
                        status = int(parts[-2])
                    except:
                        status = 0

                    logs.append({
                        "ip": ip,
                        "status": status,
                        "requests": 1
                    })

    except:
        return pd.DataFrame()

    df = pd.DataFrame(logs)

    if df.empty:
        return df

    df = df.groupby("ip").agg({
        "requests": "sum",
        "status": "mean"
    }).reset_index()

    return df