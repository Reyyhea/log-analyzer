from collections import Counter
from datetime import datetime


def detect_failed_login(logs, threshold=5):
    """Mendeteksi percobaan login gagal berulang."""

    failed_attempts = Counter()

    for log in logs:
        pesan = log.get("pesan", "").lower()
        ip = log.get("ip")

        if "failed login" in pesan and ip:
            failed_attempts[ip] += 1

    threats = []

    for ip, attempts in failed_attempts.items():
        if attempts >= threshold:
            threats.append({
                "ip": ip,
                "activity": "Multiple failed login attempts",
                "attempts": attempts,
                "risk_level": "HIGH"
            })

    return threats


def detect_unusual_time(logs, start_hour=6, end_hour=22):
    """Mendeteksi aktivitas di luar jam operasional."""

    threats = []

    for log in logs:
        waktu = log.get("waktu")

        if not waktu:
            continue

        try:
            log_time = datetime.strptime(waktu, "%H:%M:%S")

            if not (start_hour <= log_time.hour < end_hour):
                threats.append({
                    "activity": "Unusual access time",
                    "time": waktu,
                    "risk_level": "MEDIUM"
                })

        except ValueError:
            continue

    return threats


def detect_unauthorized_access(logs):
    """Mendeteksi aktivitas akses tanpa izin."""

    threats = []

    for log in logs:
        pesan = log.get("pesan", "").lower()

        if "unauthorized access" in pesan:
            threats.append({
                "activity": "Unauthorized access detected",
                "risk_level": "HIGH",
                "message": log.get("pesan", "")
            })

    return threats


def analyze_risk(logs):
    """Menggabungkan hasil deteksi ancaman."""

    threats = []

    threats.extend(detect_failed_login(logs))
    threats.extend(detect_unusual_time(logs))
    threats.extend(detect_unauthorized_access(logs))

    return threats