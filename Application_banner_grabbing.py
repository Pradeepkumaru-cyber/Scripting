import optparse
import socket
from threading import Thread, Semaphore

screenLock = Semaphore(value=1)

def connScan(tgtHost, tgtPort):
    connSkt = None
    try:
        connSkt = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        connSkt.settimeout(2)
        connSkt.connect((tgtHost, tgtPort))

        connSkt.send(b'violent')  # must be bytes
        results = connSkt.recv(100)

        screenLock.acquire()
        print(f"[+] TCP OPEN → Port {tgtPort}")
        print(f"Banner: {results.decode(errors='ignore')}")
        screenLock.release()

    except:
        screenLock.acquire()
        print(f"[-] TCP CLOSED → Port {tgtPort}")
        screenLock.release()

    finally:
        if connSkt:
            connSkt.close()


def portScan(tgtHost, tgtPorts):
    try:
        tgtIp = socket.gethostbyname(tgtHost)
        print(f"\n[+] Scanning Host: {tgtIp}")
    except:
        print("[-] Cannot resolve host")
        return

    try:
        tgtName = socket.gethostbyaddr(tgtIp)
        print(f"[+] Hostname: {tgtName[0]}")
    except:
        print(f"[+] IP: {tgtIp}")

    socket.setdefaulttimeout(2)

    threads = []

    for tgtPort in tgtPorts:
        t = Thread(target=connScan, args=(tgtHost, int(tgtPort)))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()  # wait for threads to finish


def main():
    parser = optparse.OptionParser("Usage: -H <host> -p <port1,port2,...>")
    parser.add_option('-H', dest='tgtHost', type='string', help='Specify target host')
    parser.add_option('-p', dest='tgtPorts', type='string', help='Specify ports (ex: 21,22,80)')

    (options, args) = parser.parse_args()

    tgtHost = options.tgtHost
    tgtPorts = options.tgtPorts

    if tgtHost is None or tgtPorts is None:
        print(parser.usage)
        exit(0)

    tgtPorts = tgtPorts.split(',')

    portScan(tgtHost, tgtPorts)


if __name__ == '__main__':
    main()


#To run this program example cmd : python Application_banner_grabbing.py -H <target host> -p <ports>
