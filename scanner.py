import socket

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MYSQL",
    3389: "RDP",
    8080: "HTTP-ALT"
}

def scan_target(target):

    results = []

    for port, service in COMMON_PORTS.items():

        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.1)

            result = s.connect_ex((target, port))

            if result == 0:
                results.append({
                    "port": port,
                    "service": service
                })

            s.close()

        except:
            pass

    return results