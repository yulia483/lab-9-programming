def analyze_logs(log_lines: list[str]) -> tuple[set[str], dict[str, int]]:
    """Извлекает уникальные IP и считает успешные запросы (статус 200)."""
    unique_ips: set[str] = set()
    ok_counts: dict[str, int] = {}

    for line in log_lines:
        parts = line.strip().split()
        if len(parts) != 2:
            continue
        ip, status = parts[0], parts[1]
        # Множество автоматически сохранит только уникальные IP-адреса
        unique_ips.add(ip)
        # Считаем количество ответов со статусом 200 для каждого IP
        if status == "200":
            ok_counts[ip] = ok_counts.get(ip, 0) + 1
    return unique_ips, ok_counts
# Пример данных 
logs = [
    "192.168.1.1 200",
    "10.0.0.2 404",
    "192.168.1.1 200",
    "172.16.0.5 500",
    "10.0.0.2 200",
]
ips, success_stats = analyze_logs(logs)
print("Уникальные IP:", ips)
print("Успешные запросы (200):", success_stats)
