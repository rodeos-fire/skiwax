# === Stage 18: Аномальные значения ===
# Project: SkiWax
from statistics import mean, pstdev


def detect_outliers(skis, field):
    values = [skis[i][field] for i in range(len(skis)) if field in skis[i]]
    if len(values) < 2:
        return []
    avg = mean(values)
    sd = pstdev(values)
    if sd == 0:
        return []
    threshold = 3 * sd
    return [
        {
            "value": skis[i][field],
            "deviation": abs(skis[i][field] - avg) / sd,
            "deviation_sigma": round(abs(skis[i][field] - avg) / sd, 2),
        }
        for i in range(len(skis))
        if field in skis[i] and abs(skis[i][field] - avg) > threshold
    ]


def find_anomalies(skis):
    numeric_fields = ["length", "stiffness", "last_sharpening"]
    anomalies = []
    for field in numeric_fields:
        for outlier in detect_outliers(skis, field):
            anomalies.append({
                "ski_model": skis[outlier["value"] - 1]["model"] if outlier["value"] - 1 < len(skis) else None,
                "field": field,
                "value": outlier["value"],
                "deviation_sigma": outlier["deviation_sigma"],
            })
    return anomalies
