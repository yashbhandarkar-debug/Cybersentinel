#
#
#
#
#
#
#
#
#
# this is what i wrote
# then after connecting it to main.py to start combined
# so after was the more modification
#
#
#
#
#
#
#
#
# import ipaddress
# import time
# import socket
# from datetime import datetime
#
#
# def validate_ip(target):
#     parts= target.split(".")
#
#     if len(parts) !=4:
#         return False
#
#     for part in parts:
#         if not part.isdigit():
#             return False
#         if int(part) < 0 or int(part)>255:
#             return False
#
#     return True
#
# print("=====================")
# print("    CYBERSENTINEL    ")
# print("=====================")
# target = input("Enter IP address")
# if not validate_ip(target):
#     print("Invalid ip address")
#     exit()
# try :
#     ipaddress.ip_address(target)
# except ValueError:
#     print("invalid ip address")
#     exit()
# try :
#     hostname = socket.gethostbyaddr(target)
#     print("hostname:", hostname[0])
#
# except socket.herror:
#     print("Hostname not found")
#
# try:
#     result = socket.gethostbyname(target)
#     print("IP address:", result)
# except socket.gaierror:
#     print("Invalid IP address")
#
# print("Target:",target)
#
#
# # THIS WAS WHILE PRACTICING < FOR ONLY ONE PORT
# # port =80
# # sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# # result = sock.connect_ex((target,port))
# # if result == 0 :
# #     print("port:",port,"is OPEN")
# # else :
# #     print("port:", port, "is CLOSED")
# #
# # sock.close()
#
# print("Scanning:", target)
#
#
#
# log_file = open("scan_log.txt", "a")
# log_file.write("\n--- New Scan ---\n")
# log_file.write("Target: " + target + "\n")
# scan_time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
# start_time = time.time()
# ports = range(20,26)
# print("\nStarting port scan...")
# print("------------------------------")
# open_ports = 0
# closed_ports = 0
# open_port_list = []
# risky_found = []
#
#
#
# services = {
#     21: "FTP",
#     22: "SSH",
#     25: "SMTP",
#     53: "DNS",
#
#     80: "HTTP",
#     110: "POP3",
#     143: "IMAP",
#     443: "HTTPS",
#     3306:"MySQL",
#     3389:"RDP",
#     8080:"HTTP-Proxy"
# }
#
#
# risky_ports= {
#     21: "FTP",
#     23: "Telnet",
#     3389: "RDP"
# }
#
#
# for port in ports:
#     sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     result = sock.connect_ex((target,port))
#     if result ==0:
#         print("port:",port,"is OPEN-", services.get(port, "unknown services"))
#         log_file.write("port:"+str(port)+"is OPEN\n")
#         open_ports +=1
#         open_port_list.append(port)
#     else:
#         print("port:",port,"is CLOSED")
#         closed_ports += 1
# print("\nOpen ports found")
#
# if open_port_list:
#     print(open_port_list)
# else: print("No open ports found")
# print("------------------------------")
# print("Open ports:", open_ports)
# print("Closed ports:", closed_ports)
# print("------------------------------")
#
# print(" \nRisk Analysis ")
# print("==========================")
# risk_score = 0
# for port in open_port_list:
#     if port in risky_ports:
#         service = risky_ports[port]
#         risky_found.append(port)
#         risk_score += 10
#         print(f"[warning] port {port} is open - {services}")
#         log_file.write(
#             "[Warning] Risky port "+
#             str(port)+
#             "is open- "+
#             services +"\n"
#
#         )
# print("Risk score:", risk_score)
#
# if risk_score == 0:
#     risk_level = "LOW"
# elif risk_score <= 10:
#     risk_level = "MEDIUM"
# else:
#     risk_level = "HIGH"
# print("Risk level:", risk_level)
# log_file.write("Risk Score: " + str(risk_score) + "\n")
# log_file.write("Risk Level: " + risk_level + "\n")
# if not risky_found:
#     print("No predefined risky ports detected")
# log_file.write("No predefined risky ports detected\n")
# log_file.write("===================================\n")
# log_file.write("open ports:"+ str(open_ports)+"\n")
# log_file.write("closed ports:"+ str(closed_ports)+"\n")
# end_time = time.time()
# scan_time = end_time - start_time
# print("scan completed in ", scan_time, "seconds")
# log_file.write("scan completed in " +str(scan_time)+"seconds\n")
# log_file.close()
# sock.close()
# end_time = time.time()
# print("Scan completed in ", end_time - start_time, "seconds")
# try:
#     input("\nPress enter or Ctrl+C to finish...")
# except KeyboardInterrupt:
#     print("\nCybersentinel stopped by user.")







import ipaddress
import time
import socket
from datetime import datetime


def validate_ip(target):
    parts = target.split(".")

    if len(parts) != 4:
        return False

    for part in parts:
        if not part.isdigit():
            return False

        if int(part) < 0 or int(part) > 255:
            return False

    return True


def scan_network(target):

    print("=====================")
    print("    CYBERSENTINEL    ")
    print("=====================")

    # Validate IP
    if not validate_ip(target):
        print("Invalid IP address")
        return None

    try:
        ipaddress.ip_address(target)
    except ValueError:
        print("Invalid IP address")
        return None

    # Hostname
    try:
        hostname = socket.gethostbyaddr(target)
        print("Hostname:", hostname[0])

    except socket.herror:
        print("Hostname not found")

    # IP resolution
    try:
        result = socket.gethostbyname(target)
        print("IP address:", result)

    except socket.gaierror:
        print("Invalid IP address")
        return None

    print("Target:", target)
    print("Scanning:", target)

    # Scan log
    log_file = open("scan_log.txt", "a")
    log_file.write("\n--- New Scan ---\n")
    log_file.write("Target: " + target + "\n")

    scan_time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_file.write("Timestamp: " + scan_time_stamp + "\n")

    start_time = time.time()

    # Ports
    ports = range(20, 26)

    print("\nStarting port scan...")
    print("------------------------------")

    open_ports = 0
    closed_ports = 0
    open_port_list = []
    risky_found = []

    services = {
        21: "FTP",
        22: "SSH",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        3306: "MySQL",
        3389: "RDP",
        8080: "HTTP-Proxy"
    }

    risky_ports = {
        21: "FTP",
        23: "Telnet",
        3389: "RDP"
    }

    # Port scan
    for port in ports:

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex((target, port))

        if result == 0:

            service = services.get(port, "Unknown Service")

            print(
                "Port:",
                port,
                "is OPEN -",
                service
            )

            log_file.write(
                "Port: " + str(port) + " is OPEN\n"
            )

            open_ports += 1
            open_port_list.append(port)

        else:

            print(
                "Port:",
                port,
                "is CLOSED"
            )

            closed_ports += 1

        sock.close()

    # Results
    print("\nOpen ports found")

    if open_port_list:
        print(open_port_list)
    else:
        print("No open ports found")

    print("------------------------------")
    print("Open ports:", open_ports)
    print("Closed ports:", closed_ports)
    print("------------------------------")

    # Risk analysis
    print("\nRisk Analysis")
    print("==========================")

    risk_score = 0

    for port in open_port_list:

        if port in risky_ports:

            service = risky_ports[port]

            risky_found.append(port)
            risk_score += 10

            print(
                f"[WARNING] Port {port} is open - {service}"
            )

            log_file.write(
                "[WARNING] Risky port "
                + str(port)
                + " is open - "
                + service
                + "\n"
            )

    print("Risk score:", risk_score)

    if risk_score == 0:
        risk_level = "LOW"

    elif risk_score <= 10:
        risk_level = "MEDIUM"

    else:
        risk_level = "HIGH"

    print("Risk level:", risk_level)

    log_file.write(
        "Risk Score: " + str(risk_score) + "\n"
    )

    log_file.write(
        "Risk Level: " + risk_level + "\n"
    )

    if not risky_found:
        print("No predefined risky ports detected")

    log_file.write(
        "Open ports: " + str(open_ports) + "\n"
    )

    log_file.write(
        "Closed ports: " + str(closed_ports) + "\n"
    )

    end_time = time.time()
    scan_time = end_time - start_time

    print(
        "Scan completed in",
        scan_time,
        "seconds"
    )

    log_file.write(
        "Scan completed in "
        + str(scan_time)
        + " seconds\n"
    )

    log_file.write(
        "===================================\n"
    )

    log_file.close()

    # Return scan result to main.py
    return {
        "target": target,
        "open_ports": open_port_list,
        "closed_ports": closed_ports,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "scan_time": scan_time
    }


if __name__ == "__main__":

    target = input("Enter IP address: ")

    result = scan_network(target)

    if result:
        print("\n[+] Scan finished successfully.")







