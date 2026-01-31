import optparse

# Create parser with correct usage
parser = optparse.OptionParser('usage: %prog -H <target host> -p <target port>')

# Add options
parser.add_option('-H', dest='tgtHost', type='string', help='Specify target host')
parser.add_option('-p', dest='tgtPort', type='int', help='Specify target port')

# Parse arguments
(options, args) = parser.parse_args()

tgtHost = options.tgtHost
tgtPort = options.tgtPort

# Check if required arguments are provided
if tgtHost is None or tgtPort is None:
    print(parser.usage)
    exit(0)

print(f"Target Host: {tgtHost}")
print(f"Target Port: {tgtPort}")

#To run run this command  python Nmap_port_scanner.py -H <target host> -p <ports>
