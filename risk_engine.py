HIGH_PORTS = [21, 23, 445]
MEDIUM_PORTS = [22, 135, 3389]

def get_risk(port):

    if port in HIGH_PORTS:
        return "HIGH"

    elif port in MEDIUM_PORTS:
        return "MEDIUM"

    else:
        return "LOW"


def get_recommendation(port):

    recommendations = {

        21: "FTP detected. Use SFTP instead.",

        22: "Restrict SSH access to trusted IPs.",

        23: "Telnet is insecure. Disable it.",

        135: "Limit RPC access to internal networks.",

        445: "Disable SMBv1 and apply security patches.",

        3389: "Protect RDP using MFA and VPN.",

        80: "Redirect HTTP traffic to HTTPS.",

        443: "Keep TLS certificates updated."
    }

    return recommendations.get(
        port,
        "Review security configuration."
    )