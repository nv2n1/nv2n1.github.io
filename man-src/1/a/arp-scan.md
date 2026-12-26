---

title: "arp-scan(1)"
name: "arp-scan"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arp-scan/"
description: "arp-scan – Send ARP requests to target hosts and display responses"
---

<p>arp-scan – Send ARP requests to target hosts and display responses</p> <h2>SYNOPSIS</h2>
<p>arp-scan [options] [hosts...]</p><p>Target hosts must be specified on the command line unless the --file or --localnet option is used.</p><p>Targets can be IPv4 addresses or hostnames. You can also use CIDR notation (10.0.0.0/24) (network and broadcast included), ranges (10.0.0.1-10.0.0.10), and network:mask (10.0.0.0:255.255.255.0).</p><h2>DESCRIPTION</h2>
<p><b>arp-scan</b> sends ARP request packets to the specified hosts and displays any responses received. The network interface can be specified with the <b>--interface</b> option. If no interface is specified, <b>arp-scan</b> will pick the lowest numbered, configured up interface (excluding loopback).</p>
<p><b>arp-scan</b> uses raw sockets, which requires privileges on some systems:</p>
<dl> 
<dt>Linux with POSIX.1e capabilities support using libcap:</dt> 
<dd><b>arp-scan</b> is capabilities aware. It requires <i>CAP_NET_RAW</i> in the permitted set and only enables that capability for the required functions. use <i>setcap cap_net_raw+p /path/to/arp-scan</i> to add CAP_NET_RAW to the permitted set of the arp-scan executable. Capabilities support also makes SUID root much safer because <b>arp-scan</b> will drop all capabilities except CAP_NET_RAW and will not run with full root privileges.</dd> 
<dt>BSD and macOS:</dt> 
<dd>You need read/write access to <i>/dev/bpf*</i></dd> 
<dt>Any operating system:</dt> 
<dd>Running as root or SUID root will work on any OS but other methods are preferable where possible.</dd>
</dl>
<p>ARP only operates on the local network, and cannot be routed. Although the ARP protocol uses IPv4 addresses, it is not an IP protocol and <b>arp-scan</b> can be used on interfaces without an IPv4 address.</p>
<p>One ARP request is sent for each target. If a host does not respond, the request will be re-sent once more. The number of retries can be changed with the <b>--retry</b> option. Reducing the number of retries will reduce the scanning time at the risk of missing some results due to packet loss.</p>
<p>You can specify the bandwidth that <b>arp-scan</b> will use with the <b>--bandwidth</b> option. The default is 256000 bits per second. Increasing the bandwidth will reduce scanning time, but setting the bandwidth too high may cause a high broadcast packet rate. Another way to specify the packet rate is with the <b>--interval</b> option.</p>
<p>The time for a single-pass scan (i.e. with <b>--retry</b>=1) is:</p>
<p> <math> <mrow><mi fontstyle="italic">time</mi><mo>=</mo><mi>n</mi><mo>×</mo><mi>i</mi><mo>+</mo><mi>t</mi><mo>+</mo><mi>o</mi></mrow> </math>
</p>
<p>Where <i>n</i> is the number of hosts, <i>i</i> is the interval (given with <b>--interval</b> or calculated from <b>--bandwidth</b>), <i>t</i> is the timeout (specified with <b>--timeout</b>) and <i>o</i> is the overhead time taken to load the target list and read the MAC/Vendor mapping files. The overhead is normally negligible (typically around 100ms) but can be reduced further by the <b>--quiet</b> option. For small lists of hosts, the timeout value will dominate, but for large lists the packet interval is the most important value.</p>
<p>Any part of the ARP request may be modified through the use of the <b>--arpXXX</b> options as shown in the table below:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td colspan="4" style="text-align: center;"><b>ARP Request Packet Options</b></td> </tr> <tr style="border-bottom-style: double;"> <td style="border-right-style: solid;"><b>Field</b></td> <td style="border-right-style: solid;"><b>Bits</b></td> <td style="border-right-style: solid;"><b>Option</b></td> <td><b>Default</b></td> </tr> <tr> <td style="border-right-style: solid;">ar$hrd</td> <td style="border-right-style: solid;">16</td> <td style="border-right-style: solid;">--arphrd</td> <td>1 (ARPHRD_ETHER)</td> </tr> <tr> <td style="border-right-style: solid;">ar$pro</td> <td style="border-right-style: solid;">16</td> <td style="border-right-style: solid;">--arppro</td> <td>0x0800</td> </tr> <tr> <td style="border-right-style: solid;">ar$hln</td> <td style="border-right-style: solid;">8</td> <td style="border-right-style: solid;">--arphln</td> <td>6 (ETH_ALEN)</td> </tr> <tr> <td style="border-right-style: solid;">ar$pln</td> <td style="border-right-style: solid;">8</td> <td style="border-right-style: solid;">--arppln</td> <td>4 (IPv4)</td> </tr> <tr> <td style="border-right-style: solid;">ar$op</td> <td style="border-right-style: solid;">16</td> <td style="border-right-style: solid;">--arpop</td> <td>1 (ARPOP_REQUEST)</td> </tr> <tr> <td style="border-right-style: solid;">ar$sha</td> <td style="border-right-style: solid;">48</td> <td style="border-right-style: solid;">--arpsha</td> <td>interface h/w address</td> </tr> <tr> <td style="border-right-style: solid;">ar$spa</td> <td style="border-right-style: solid;">32</td> <td style="border-right-style: solid;">--arpspa</td> <td>interface IPv4 address</td> </tr> <tr> <td style="border-right-style: solid;">ar$tha</td> <td style="border-right-style: solid;">48</td> <td style="border-right-style: solid;">--arptha</td> <td>00:00:00:00:00:00</td> </tr> <tr> <td style="border-right-style: solid;">ar$tpa</td> <td style="border-right-style: solid;">32</td> <td style="border-right-style: solid;">None</td> <td>target host IPv4 address</td> </tr>
</table>
<p>The most common option is <b>--arpspa</b>, which sets the source IPv4 address in the ARP request, allowing the ARP request to use a different source address from the interface address. This allows the use of <b>arp-scan</b> on interfaces with no IPv4 address. Note: Setting <i>ar$spa</i> to the target's IP address causes some operating systems to report an address clash when they receive an ARP request for their own address.</p>
<p>You can also change the values in the Ethernet frame header as shown below:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td colspan="4" style="text-align: center;"><b>Ethernet Header Options</b></td> </tr> <tr style="border-bottom-style: double;"> <td style="border-right-style: solid;"><b>Field</b></td> <td style="border-right-style: solid;"><b>Bits</b></td> <td style="border-right-style: solid;"><b>Option</b></td> <td><b>Default</b></td> </tr> <tr> <td style="border-right-style: solid;">Dest Address</td> <td style="border-right-style: solid;">48</td> <td style="border-right-style: solid;">--destaddr</td> <td>ff:ff:ff:ff:ff:ff</td> </tr> <tr> <td style="border-right-style: solid;">Source Address</td> <td style="border-right-style: solid;">48</td> <td style="border-right-style: solid;">--srcaddr</td> <td>interface address</td> </tr> <tr> <td style="border-right-style: solid;">Protocol Type</td> <td style="border-right-style: solid;">16</td> <td style="border-right-style: solid;">--prototype</td> <td>0x0806 (ARP)</td> </tr>
</table>
<p>The <b>--destaddr</b> option which sets the destination Ethernet address is the only one that is commonly used.</p>
<p>By default, ARP responses are displayed in the following format:</p>
<table> <tr> <td>&lt;IPv4 Address&gt;</td> <td>&lt;MAC Address&gt;</td> <td>&lt;Vendor Details&gt;</td> </tr>
</table>
<p>Where <i>IPv4 Address</i> is the IP address of the responding target, <i>MAC Address</i> is its link-layer address and <i>Vendor Details</i> are the vendor details decoded from the hardware address. The output fields are separated by a single tab character. You can change the output format with the <b>--format</b> option.</p>
<p>The responses are displayed in the order they are received, which can be different from the order the requests were sent because some hosts may respond quicker than others.</p>
<p>The vendor decoding uses the files <i>ieee-oui.txt</i> and <i>mac-vendor.txt</i>. <i>ieee-oui.txt</i> is generated from the IEEE <i>MA-L</i> (OUI), <i>MA-M</i>, <i>MA-S</i> (OUI36) and <i>IAB</i> registries. <i>mac-vendor.txt</i> contains additional MAC to Vendor mappings, and can be used to add custom mappings. <b>get-oui</b> can be used to update <i>ieee-oui.txt</i> with the latest data from the IEEE registries.</p>
<p>All IPv4 hosts should respond to ARP request packets, including hosts with packet filtering such as firewalls. This makes <b>arp-scan</b> a useful tool to discover all active IPv4 hosts on the local network.</p> <h2>OPTIONS</h2>
<p>Where an option takes a value, that value is specified as a letter in angle brackets. The letter indicates the type of data that is expected:</p>
<dl> 
<dt><b>&lt;s&gt;</b></dt> 
<dd>Character string.</dd> 
<dt><b>&lt;i&gt;</b></dt> 
<dd>Decimal integer, or hex if preceeded by 0x e.g. 2048 or 0x800.</dd> 
<dt><b>&lt;f&gt;</b></dt> 
<dd>Floating point decimal number.</dd> 
<dt><b>&lt;m&gt;</b></dt> 
<dd>MAC address, e.g. 01:23:45:67:89:ab or 01-23-45-67-89-ab (case insensitive)</dd> 
<dt><b>&lt;a&gt;</b></dt> 
<dd>IPv4 address e.g. 10.0.0.1</dd> 
<dt><b>&lt;h&gt;</b></dt> 
<dd>Hex encoded binary data. No leading 0x. (case insensitive).</dd> 
<dt><b>&lt;x&gt;</b></dt> 
<dd>Something else - see option description.</dd>
</dl> <h3>General Options</h3>
<dl> 
<dt><b>--help</b> or <b>-h</b></dt> 
<dd>Display this usage message and exit.</dd> 
<dt><b>--verbose</b> or <b>-v</b></dt> 
<dd>Display verbose progress messages. Can be used than once to increase verbosity. Max=3.</dd> 
<dt><b>--version</b> or <b>-V</b></dt> 
<dd>Display program version and exit. Displays the version, license details, libpcap version, and whether POSIX.1e capability support is included.</dd> 
<dt><b>--interface</b>=<i>&lt;s&gt;</i> or <b>-I </b><i>&lt;s&gt;</i></dt> 
<dd>Use network interface <i>&lt;s&gt;</i>. If this option is not specified, arp-scan will search the system interface list for the lowest numbered, configured up interface (excluding loopback).</dd>
</dl> <h3>Host Selection</h3>
<dl> 
<dt><b>--file</b>=<i>&lt;s&gt;</i> or <b>-f </b><i>&lt;s&gt;</i></dt> 
<dd>Read hostnames or addresses from the specified file. One name or address pattern per line. Use &quot;-&quot; for stdin.</dd> 
<dt><b>--localnet</b> or <b>-l</b></dt> 
<dd>Generate addresses from interface configuration. Generates list from interface address and netmask (network and broadcast included). You cannot use the <b>--file</b> option or give targets on the command line. Use <b>--interface</b> to specify the interface.</dd>
</dl> <h3>MAC/Vendor Mapping Files</h3>
<dl> 
<dt><b>--ouifile</b>=<i>&lt;s&gt;</i> or <b>-O </b><i>&lt;s&gt;</i></dt> 
<dd>Use IEEE registry vendor mapping file <i>&lt;s&gt;</i>. Default is <i>ieee-oui.txt</i> in the current directory. If that is not found <i>/usr/share/arp-scan/ieee-oui.txt</i> is used.</dd> 
<dt><b>--macfile</b>=<i>&lt;s&gt;</i> or <b>-m </b><i>&lt;s&gt;</i></dt> 
<dd>Use custom vendor mapping file <i>&lt;s&gt;</i>. Default is <i>mac-vendor.txt</i> in the current directory. If that is not found <i>/etc/arp-scan/mac-vendor.txt</i> is used.</dd>
</dl> <h3>Output Format Control</h3>
<dl> 
<dt><b>--quiet</b> or <b>-q</b></dt> 
<dd>Display minimal output for each responding host. Only the IP address and MAC address are displayed. Reduces memory usage by about 5MB because the vendor mapping files are not used. Only the <i>${ip}</i> and <i>${mac}</i> fields are available for the <b>--format</b> option if <b>--quiet</b> is specified.</dd> 
<dt><b>--plain</b> or <b>-x</b></dt> 
<dd>Supress header and footer text. Only display the responding host details. Useful if the output will be parsed by a script.</dd> 
<dt><b>--ignoredups</b> or <b>-g</b></dt> 
<dd>Don't display duplicate packets. By default duplicate packets are flagged with <i>(DUP: n)</i> where <i>n</i> is the number of times this host has responded.</dd> 
<dt><b>--rtt</b> or <b>-D</b></dt> 
<dd>Calculate and display the packet round-trip time. The time is displayed in milliseconds and fractional microseconds. Makes the <i>${rtt}</i> field available for <b>--format</b>.</dd> 
<dt><b>--format</b>=<i>&lt;s&gt;</i> or <b>-F </b><i>&lt;s&gt;</i></dt> 
<dd>Specify the output format string. The format is a string that will be output for each responding host. Host details can be included by inserting references to fields using the syntax &quot;<i>${field[;width]}</i>&quot;. Fields are displayed right- aligned unless the width is negative in which case left alignment will be used. The following case- insensitive field names are recognised:  <table> <tr> <td>IP</td> <td>Host IPv4 address in dotted quad format</td> </tr> <tr> <td>Name</td> <td>Host name if <b>--resolve</b> option given</td> </tr> <tr> <td>MAC</td> <td>Host MAC address xx:xx:xx:xx:xx:xx</td> </tr> <tr> <td>HdrMAC</td> <td>Ethernet source addr if different</td> </tr> <tr> <td>Vendor</td> <td>Vendor details string</td> </tr> <tr> <td>Padding</td> <td>Padding after ARP packet in hex if nonzero</td> </tr> <tr> <td>Framing</td> <td>Framing type if not Ethernet_II</td> </tr> <tr> <td>VLAN</td> <td>802.1Q VLAN ID if present</td> </tr> <tr> <td>Proto</td> <td>ARP protocol if not 0x0800</td> </tr> <tr> <td>DUP</td> <td>Packet number for duplicate packets (&gt;1)</td> </tr> <tr> <td>RTT</td> <td>Round trip time if <b>--rtt</b> option given</td> </tr> </table> <p>Only the <i>${ip}</i> and <i>${mac}</i> fields are available if the <b>--quiet</b> option is specified.</p> <p>Any characters that are not fields are output verbatim. &quot;\&quot; introduces escapes:</p>  <table> <tr> <td>\n</td> <td>newline</td> </tr> <tr> <td>\r</td> <td>carriage return</td> </tr> <tr> <td>\t</td> <td>tab</td> </tr> <tr> <td>\</td> <td>suppress special meaning for following character</td> </tr> </table> <p>You should enclose the <b>--format</b> argument in 'single quotes' to protect special characters from the shell.</p> <p>Example: --format='${ip}\t${mac}\t${vendor}'</p> </dd>
</dl> <h3>Host List Randomisation</h3>
<dl> 
<dt><b>--random</b> or <b>-R</b></dt> 
<dd>Randomise the target host list.</dd> 
<dt><b>--randomseed</b>=<i>&lt;i&gt;</i></dt> 
<dd>Seed the pseudo random number generator. Useful if you want a reproducible <b>--random</b> order.</dd>
</dl> <h3>Output Timing and Retry</h3>
<dl> 
<dt><b>--retry</b>=<i>&lt;i&gt;</i> or <b>-r </b><i>&lt;i&gt;</i></dt> 
<dd>Set total number of attempts per host to <i>&lt;i&gt;</i>, default=2.</dd> 
<dt><b>--backoff</b>=<i>&lt;f&gt;</i> or <b>-b </b><i>&lt;f&gt;</i></dt> 
<dd>Set backoff factor to <i>&lt;f&gt;</i>, default=1.50. Multiplies timeout by <i>&lt;f&gt;</i> for each pass.</dd> 
<dt><b>--timeout</b>=<i>&lt;i&gt;</i> or <b>-t </b><i>&lt;i&gt;</i></dt> 
<dd>Set initial per host timeout to <i>&lt;i&gt;</i> ms, default=500. This timeout is for the first packet sent to each host. subsequent timeouts are multiplied by the backoff factor which is set with <b>--backoff</b>.</dd> 
<dt><b>--interval</b>=<i>&lt;x&gt;</i> or <b>-i </b><i>&lt;x&gt;</i></dt> 
<dd>Set minimum packet interval to <i>&lt;x&gt;</i>. This controls the outgoing bandwidth usage by limiting the packet rate. If you want to use up to a given bandwidth it is easier to use the --bandwidth option instead. The interval is in milliseconds, or microseconds if &quot;u&quot; is appended.</dd> 
<dt><b>--bandwidth</b>=<i>&lt;x&gt;</i> or <b>-B </b><i>&lt;x&gt;</i></dt> 
<dd>Set outbound bandwidth to <i>&lt;x&gt;</i>, default=256000. The value is in bits per second. Append <i>K</i> for kilobits or <i>M</i> for megabits (decimal multiples). You cannot specify both <b>--interval</b> and <b>--bandwidth</b>.</dd>
</dl> <h3>DNS Resolution</h3>
<dl> 
<dt><b>--numeric</b> or <b>-N</b></dt> 
<dd>Targets must be IP addresses, not hostnames. Can reduce startup time for large target lists.</dd> 
<dt><b>--resolve</b> or <b>-d</b></dt> 
<dd>Resolve responding addresses to hostnames. The default output format will display the hostname instead of the IPv4 address. This option makes the <i>${name}</i> field available for the <b>--format</b> option.</dd>
</dl> <h3>Output ARP Packet</h3>
<dl> 
<dt><b>--arpsha</b>=<i>&lt;m&gt;</i> or <b>-u </b><i>&lt;m&gt;</i></dt> 
<dd>Set the ARP source Ethernet address. Sets the 48-bit <i>ar$sha</i> field but does not change the hardware address in the frame header, see <b>--srcaddr</b> for how to change that address. Default is the Ethernet address of the outgoing interface.</dd> 
<dt><b>--arptha</b>=<i>&lt;m&gt;</i> or <b>-w </b><i>&lt;m&gt;</i></dt> 
<dd>Set the ARP target Ethernet address. Sets the 48-bit <i>ar$tha</i> field. The default is zero, because this field is not used for ARP request packets.</dd> 
<dt><b>--arphrd</b>=<i>&lt;i&gt;</i> or <b>-H </b><i>&lt;i&gt;</i></dt> 
<dd>Set the ARP hardware type, default=<i>1</i>. Sets the 16-bit <i>ar$hrd</i> field. The default is <i>1</i> (<i>ARPHRD_ETHER</i>). Many operating systems also respond to <i>6</i> (<i>ARPHRD_IEEE802</i>).</dd> 
<dt><b>--arppro</b>=<i>&lt;i&gt;</i> or <b>-p </b><i>&lt;i&gt;</i></dt> 
<dd>Set the ARP protocol type, default=<i>0x0800</i>. Sets the 16-bit <i>ar$pro</i> field. Most operating systems only respond to <i>0x0800</i> (IPv4).</dd> 
<dt><b>--arphln</b>=<i>&lt;i&gt;</i> or <b>-a </b><i>&lt;i&gt;</i></dt> 
<dd>Set the hardware address length, default=<i>6</i>. Sets the 8-bit <i>ar$hln</i> field. The lengths of the <i>ar$sha</i> and <i>ar$tha</i> fields are not changed by this option; it only changes the <i>ar$hln</i> field.</dd> 
<dt><b>--arppln</b>=<i>&lt;i&gt;</i> or <b>-P </b><i>&lt;i&gt;</i></dt> 
<dd>Set the protocol address length, default=<i>4</i>. Sets the 8-bit <i>ar$pln</i> field. The lengths of the <i>ar$spa</i> and <i>ar$tpa</i> fields are not changed by this option; it only changes the <i>ar$pln</i> field.</dd> 
<dt><b>--arpop</b>=<i>&lt;i&gt;</i> or <b>-o </b><i>&lt;i&gt;</i></dt> 
<dd>Specify the ARP operation, default=<i>1</i>. Sets the 16-bit <i>ar$op</i> field. Most operating systems only respond to the value 1 (ARPOP_REQUEST).</dd> 
<dt><b>--arpspa</b>=<i>&lt;a&gt;</i> or <b>-s </b><i>&lt;a&gt;</i></dt> 
<dd>Set the source IPv4 address. The address should be in dotted quad format, or the string &quot;<i>dest</i>&quot; which sets the source address to the target host address. The default is the outgoing interface address. Sets the 32-bit <i>ar$spa</i> field. Some operating systems only respond if the source address is within the network of the receiving interface. Setting <i>ar$spa</i> to the destination IP address can cause some operating systems to report an address clash.</dd>
</dl> <h3>Output Ethernet Header</h3>
<dl> 
<dt><b>--srcaddr</b>=<i>&lt;m&gt;</i> or <b>-S </b><i>&lt;m&gt;</i></dt> 
<dd>Set the source Ethernet MAC address. Default is the interface MAC address. This sets the address in the Ethernet header. It does not change the address in the ARP packet: use <b>--arpsha</b> to change that address.</dd> 
<dt><b>--destaddr</b>=<i>&lt;m&gt;</i> or <b>-T </b><i>&lt;m&gt;</i></dt> 
<dd>Set the destination MAC address. Sets the destination address in the Ethernet header. Default is <i>ff:ff:ff:ff:ff:ff</i> (broadcast) Hosts also respond if the request is sent to their unicast address, or to a multicast address they are listening on.</dd> 
<dt><b>--prototype</b>=<i>&lt;i&gt;</i> or <b>-y </b><i>&lt;i&gt;</i></dt> 
<dd>Sets the Ethernet protocol type, default=<i>0x0806</i>. This sets the protocol type field in the Ethernet header.</dd> 
<dt><b>--llc</b> or <b>-L</b></dt> 
<dd>Use RFC 1042 LLC/SNAP encapsulation for 802.2 networks. <b>arp-scan</b> will decode and display ARP responses in both Ethernet-II and IEEE 802.2 formats irrespective of this option.</dd> 
<dt><b>--vlan</b>=<i>&lt;i&gt;</i> or <b>-Q </b><i>&lt;i&gt;</i></dt> 
<dd>Use 802.1Q tagging with VLAN id <i>&lt;i&gt;</i>. The id should be in the range 0 to 4095. arp-scan will decode and display ARP responses in 802.1Q format irrespective of this option.</dd>
</dl> <h3>Misc Options</h3>
<dl> 
<dt><b>--limit</b>=<i>&lt;i&gt;</i> or <b>-M </b><i>&lt;i&gt;</i></dt> 
<dd>Exit after the specified number of hosts have responded. <b>arp-scan</b> will exit with status 1 if the number of responding hosts is less than the limit. Can be used in scripts to check if fewer hosts respond without having to parse the output.</dd> 
<dt><b>--pcapsavefile</b>=<i>&lt;s&gt;</i> or <b>-W </b><i>&lt;s&gt;</i></dt> 
<dd>Write received packets to pcap savefile <i>&lt;s&gt;</i>. ARP responses will be written to the specified file as well as being decoded and displayed.</dd> 
<dt><b>--snap</b>=<i>&lt;i&gt;</i> or <b>-n </b><i>&lt;i&gt;</i></dt> 
<dd>Set the pcap snap length to <i>&lt;i&gt;</i>. Default=64. Specifies the frame capture length, including the Ethernet header. The default is normally sufficient.</dd> 
<dt><b>--retry-send</b>=<i>&lt;i&gt;</i> or <b>-Y </b><i>&lt;i&gt;</i></dt> 
<dd>Set number of send attempts, default=20.</dd> 
<dt><b>--retry-send-interval</b>=<i>&lt;i&gt;</i> or <b>-E </b><i>&lt;i&gt;</i></dt> 
<dd>Set interval between send attempts. Interval is in milliseconds or microseconds if &quot;u&quot; is appended. default=5.</dd> 
<dt><b>--padding</b>=<i>&lt;h&gt;</i> or <b>-A </b><i>&lt;h&gt;</i></dt> 
<dd>Specify padding after packet data. Set padding after the ARP request to hex value &lt;h&gt;.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>arp-scan</b> will exit with 0 on successful completion or &gt;0 if an error was encountered.</p>
<p>If the <i>--limit</i> option is specified, <b>arp-scan</b> will also exit with a non-zero exit code if the number of responding hosts is less than the specified limit.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/arp-scan/ieee-oui.txt</i></dt> 
<dd>List of IEEE OUI (Organisationally Unique Identifier) to vendor mappings.</dd> 
<dt><i>/etc/arp-scan/mac-vendor.txt</i></dt> 
<dd>List of other Ethernet MAC to vendor mappings, including local additions.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Simple Scan</h3>
<p>Scan the default network using the interface IPv4 configuration to generate the list of hosts to scan.</p>

<pre>$ arp-scan --localnet
Interface: eth0, type: EN10MB, MAC: 50:65:f3:f0:6d:7c, IPv4: 10.0.0.106
Starting arp-scan 1.9.9 with 256 hosts (https://github.com/royhills/arp-scan)
10.0.0.14       a4:1f:72:7f:25:bb       Dell Inc.
10.0.0.22       10:60:4b:73:43:de       Hewlett Packard
10.0.0.74       00:0c:29:90:07:e9       VMware, Inc.
10.0.0.75       00:0c:29:66:9e:c2       VMware, Inc.
10.0.0.76       00:0c:29:d0:e1:ea       VMware, Inc.
10.0.0.82       9c:b6:54:bb:f3:ec       Hewlett Packard
10.0.0.84       00:21:9b:fd:b9:b3       Dell Inc.
10.0.0.85       00:02:b3:eb:5a:f8       Intel Corporation
10.0.0.91       00:9c:02:a5:7b:29       Hewlett Packard
10.0.0.92       d4:ae:52:d0:07:6f       Dell Inc.
10.0.0.93       d4:ae:52:d0:04:9b       Dell Inc.
10.0.0.96       9c:b6:54:bb:f5:35       Hewlett Packard
10.0.0.97       00:0c:29:0e:95:20       VMware, Inc.
10.0.0.104      50:65:f3:f0:70:a4       Hewlett Packard
15 packets received by filter, 0 packets dropped by kernel
Ending arp-scan 1.9.9: 256 hosts scanned in 1.532 seconds (167.10 hosts/sec). 14 responded</pre> <h3>Output Formatting</h3>
<p>Scan all hosts in <i>10.0.0.0/24</i> using interface <i>eth0</i>. Calculate round-trip time and display in aligned columns using a custom format.</p>

<pre>$ arp-scan -I eth0 --rtt --format='|${ip;-15}|${mac}|${rtt;8}|' 10.0.0.0/24
Interface: eth0, type: EN10MB, MAC: 50:65:f3:f0:6d:7c, IPv4: 10.0.0.106
Starting arp-scan 1.9.9 with 256 hosts (https://github.com/royhills/arp-scan)
|10.0.0.14      |a4:1f:72:7f:25:bb|   0.280|
|10.0.0.22      |10:60:4b:73:43:de|   0.293|
|10.0.0.74      |00:0c:29:90:07:e9|   0.380|
|10.0.0.75      |00:0c:29:66:9e:c2|   0.311|
|10.0.0.76      |00:0c:29:d0:e1:ea|   0.326|
|10.0.0.82      |9c:b6:54:bb:f3:ec|   0.216|
|10.0.0.84      |00:21:9b:fd:b9:b3|   0.244|
|10.0.0.85      |00:02:b3:eb:5a:f8|   0.244|
|10.0.0.91      |00:9c:02:a5:7b:29|   0.209|
|10.0.0.92      |d4:ae:52:d0:07:6f|   0.289|
|10.0.0.93      |d4:ae:52:d0:04:9b|   0.278|
|10.0.0.96      |9c:b6:54:bb:f5:35|   0.255|
|10.0.0.97      |00:0c:29:0e:95:20|   0.288|
|10.0.0.104     |50:65:f3:f0:70:a4|   0.263|
14 packets received by filter, 0 packets dropped by kernel
Ending arp-scan 1.9.9: 256 hosts scanned in 2.032 seconds (125.98 hosts/sec). 14 responded</pre> <h3>CSV Output</h3>
<p><b>--plain</b> removes extraneous output.</p>

<pre>$ arp-scan -I eth0 --plain --format='${ip},${mac},&quot;${vendor}&quot;' 10.0.0.0/24
10.0.0.14,a4:1f:72:7f:25:bb,&quot;Dell Inc.&quot;
10.0.0.22,10:60:4b:73:43:de,&quot;Hewlett Packard&quot;
10.0.0.74,00:0c:29:90:07:e9,&quot;VMware, Inc.&quot;
10.0.0.75,00:0c:29:66:9e:c2,&quot;VMware, Inc.&quot;
10.0.0.76,00:0c:29:d0:e1:ea,&quot;VMware, Inc.&quot;
10.0.0.82,9c:b6:54:bb:f3:ec,&quot;Hewlett Packard&quot;
10.0.0.84,00:21:9b:fd:b9:b3,&quot;Dell Inc.&quot;
10.0.0.85,00:02:b3:eb:5a:f8,&quot;Intel Corporation&quot;
10.0.0.91,00:9c:02:a5:7b:29,&quot;Hewlett Packard&quot;
10.0.0.92,d4:ae:52:d0:07:6f,&quot;Dell Inc.&quot;
10.0.0.93,d4:ae:52:d0:04:9b,&quot;Dell Inc.&quot;
10.0.0.96,9c:b6:54:bb:f5:35,&quot;Hewlett Packard&quot;
10.0.0.97,00:0c:29:0e:95:20,&quot;VMware, Inc.&quot;
10.0.0.104,50:65:f3:f0:70:a4,&quot;Hewlett Packard&quot;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-get-oui/">get-oui</a></b>(1)</p>
<p><b><a href="/docs/linux/man/1-arp-fingerprint/">arp-fingerprint</a></b>(1)</p>
<p><i>http://www.royhills.co.uk/wiki/</i> The arp-scan wiki page.</p>
<p><i>https://github.com/royhills/arp-scan</i> The arp-scan homepage.</p>
