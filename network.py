import socket


def get_lan_ip():
    """Локальный IP в Wi‑Fi/LAN (для доступа с других устройств в сети)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("8.8.8.8", 80))
            return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"


def build_app_urls(host, port):
    port = int(port)
    lan_ip = get_lan_ip()
    local = f"http://127.0.0.1:{port}"
    network = f"http://{lan_ip}:{port}" if lan_ip != "127.0.0.1" else local
    return local, network
