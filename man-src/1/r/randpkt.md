---

title: "randpkt(1)"
name: "randpkt"
section: "1"
letter: "r"
url: "/docs/linux/man/1-randpkt/"
description: "randpkt – Random packet generator"
---

<p>randpkt – Random packet generator</p> <h2>SYNOPSIS</h2>
<p>randpkt [ -b &lt;maxbytes&gt; ] [ -c &lt;count&gt; ] [ -F &lt;file format&gt; ] [ -r ] [ -t &lt;type&gt; ] &lt;filename&gt;</p><p>randpkt -h|--help</p><p>randpkt -v|--version</p><h2>DESCRIPTION</h2>
<p><b>randpkt</b> is a small utility that creates a trace file full of random packets.</p>
<p>By creating many randomized packets of a certain type, you can test packet sniffers to see how well they handle malformed packets. The sniffer can never trust the data that it sees in the packet because you can always sniff a very bad packet that conforms to no standard. <b>randpkt</b> produces <i>very bad</i> packets.</p>
<p>When creating packets of a certain type, <b>randpkt</b> uses a sample packet that is stored internally to <b>randpkt</b>. It uses this as the starting point for your random packets, and then adds extra random bytes to the end of this sample packet.</p>
<p>For example, if you choose to create random ARP packets, <b>randpkt</b> will create a packet which contains a predetermined Ethernet II header, with the Type field set to ARP. After the Ethernet II header, it will put a random number of bytes with random values.</p> <h2>OPTIONS</h2>
<p>-b &lt;maxbytes&gt;</p> <p>Default 5000.</p>
<p>Defines the maximum number of bytes added to the sample packet. If you choose a <b>maxbytes</b> value that is less than the size of the sample packet, then your packets would contain only the sample packet... not much variance there! <b>randpkt</b> exits on that condition.</p> <p>-c &lt;count&gt;</p> <p>Default 1000.</p>
<p>Defines the number of packets to generate.</p> <p>-F &lt;file format&gt;</p> <p>Default <b>pcapng</b>.</p>
<p>Sets the file format of the output capture file. <b>randpkt</b> can write the file in several formats; <b>randpkt -F</b> provides a list of the available output formats. Note that not all output formats support all packet types.</p> <p>-h|--help</p>
<p>Print the version number and options and exit.</p>
<p>-r</p> <p>The packet type is determined randomly for each packet. This requires an output format that can support different encapsulations per packet, like <b>pcapng</b>.</p> <p>-t &lt;type&gt;</p> <p>Default Ethernet II frame.</p>
<p>Defines the type of packet to generate:</p>
 <pre>arp             Address Resolution Protocol
bgp             Border Gateway Protocol
bvlc            BACnet Virtual Link Control
dns             Domain Name Service
eth             Ethernet
fddi            Fiber Distributed Data Interface
giop            General Inter-ORB Protocol
icmp            Internet Control Message Protocol
ip              Internet Protocol
ipv6            Internet Protocol Version 6
llc             Logical Link Control
m2m             WiMAX M2M Encapsulation Protocol
megaco          MEGACO
nbns            NetBIOS-over-TCP Name Service
ncp2222         NetWare Core Protocol
sctp            Stream Control Transmission Protocol
syslog          Syslog message
tds             TDS NetLib
tcp             Transmission Control Protocol
tr              Token-Ring
udp             User Datagram Protocol
usb             Universal Serial Bus
usb-linux       Universal Serial Bus with Linux specific header</pre> <p>-v|--version</p>
<p>Print the full version information and exit.</p> <h2>DIAGNOSTIC OPTIONS</h2>
<p>--log-level &lt;level&gt;</p>
<p>Set the active log level. Supported levels in lowest to highest order are &quot;noisy&quot;, &quot;debug&quot;, &quot;info&quot;, &quot;message&quot;, &quot;warning&quot;, &quot;critical&quot;, and &quot;error&quot;. Messages at each level and higher will be printed, for example &quot;warning&quot; prints &quot;warning&quot;, &quot;critical&quot;, and &quot;error&quot; messages and &quot;noisy&quot; prints all messages. Levels are case insensitive.</p>
<p>--log-fatal &lt;level&gt;</p>
<p>Abort the program if any messages are logged at the specified level or higher. For example, &quot;warning&quot; aborts on any &quot;warning&quot;, &quot;critical&quot;, or &quot;error&quot; messages.</p>
<p>--log-domains &lt;list&gt;</p>
<p>Only print messages for the specified log domains, e.g. &quot;GUI,Epan,sshdump&quot;. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-debug &lt;list&gt;</p>
<p>Force the specified domains to log at the &quot;debug&quot; level. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-noisy &lt;list&gt;</p>
<p>Force the specified domains to log at the &quot;noisy&quot; level. List of domains must be comma-separated. Can be negated with &quot;!&quot; as the first character (inverts the match).</p>
<p>--log-fatal-domains &lt;list&gt;</p>
<p>Abort the program if any messages are logged for the specified log domains. List of domains must be comma-separated.</p>
<p>--log-file &lt;path&gt;</p>
<p>Write log messages and stderr output to the specified file.</p> <h2>EXAMPLES</h2>
<p>To see a description of the randpkt options use:</p>
 <pre>randpkt</pre> <p>To generate a capture file with 1000 DNS packets use:</p>
 <pre>randpkt -b 500 -t dns rand_dns.pcapng</pre> <p>To generate a small capture file with just a single LLC frame use:</p>
 <pre>randpkt -b 100 -c 1 -t llc single_llc.pcapng</pre> <h2>SEE ALSO</h2>
<p>pcap(3), <a href="/docs/linux/man/1-editcap/">editcap</a>(1)</p>
