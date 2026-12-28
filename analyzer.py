def count_logs(logs):
    """Menghitung total seluruh log."""
    return len(logs)


def count_by_level(logs):
    """Menghitung jumlah log berdasarkan level."""

    result = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    for log in logs:
        level = log.get("level", "").upper()

        if level in result:
            result[level] += 1

    return result


def filter_by_date(logs, tanggal):
    """Memfilter log berdasarkan tanggal."""

    return [
        log for log in logs
        if log.get("tanggal") == tanggal
    ]


def filter_by_level(logs, level):
    """Memfilter log berdasarkan level."""

    return [
        log for log in logs
        if log.get("level", "").upper() == level.upper()
    ]


def search_keyword(logs, keyword):
    """Mencari kata kunci dalam pesan log."""

    return [
        log for log in logs
        if keyword.lower() in log.get("pesan", "").lower()
    ]