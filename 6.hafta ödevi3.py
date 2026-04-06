logs = ["INFO", "ERROR", "INFO", "WARN", "ERROR", "ERROR"]
frekans = {seviye: logs.count(seviye) for seviye in set(logs)}

print("Log Frekansları:", frekans)