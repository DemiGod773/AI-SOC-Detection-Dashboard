from sklearn.ensemble import IsolationForest
from parser import parse_logs
from logger import save_event
import time

def detect_anomalies():
    data = parse_logs()

    if data.empty:
        return []

    model = IsolationForest(contamination=0.2)
    data['anomaly'] = model.fit_predict(data[['requests']])

    results = []

    for _, row in data.iterrows():
        score = row['requests']

        if score > 150:
            threat = "CRITICAL"
        elif score > 100:
            threat = "HIGH"
        elif score > 50:
            threat = "MEDIUM"
        else:
            threat = "LOW"

        if row['anomaly'] == -1 or threat != "LOW":
            event = {
                "ip": row['ip'],
                "requests": int(row['requests']),
                "threat": threat,
                "time": time.strftime("%H:%M:%S")
            }

            save_event(event)
            results.append(event)

    return results


def get_top_attackers():
    data = parse_logs()

    if data.empty:
        return []

    data = data.sort_values(by="requests", ascending=False)
    return data.head(5).to_dict(orient='records')