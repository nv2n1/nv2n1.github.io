---
title: "dhcp_probe(8)"
name: "dhcp_probe"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcp_probe/"
description: "dhcp_probe – locate DCHP and BootP servers on a directly-attached network"
---

<p>dhcp_probe – locate DCHP and BootP servers on a directly-attached network</p> <h2>SYNOPSIS</h2>
<pre><code>dhcp_probe [ -c config_file ] [ -d debuglevel ] [ -f ] [ -h ] [ -l log_file ] [ -o capture_file ] [ -p pid_file ] [ -Q vlan_id ] [ -s capture_bufsize ] [ -T ] [ -v ] [ -w cwd ] interface_name</code></pre><h2>DESCRIPTION</h2>
<p>dhcp_probe attempts to discover DHCP and BootP servers on a directly-attached Ethernet network. A network administrator can use this tool to locate unauthorized DHCP and BootP servers.</p>
<p>The program must be run with root privilege.</p>
<p>The program periodically broadcasts a number of DHCP and BootP request packets out a single physical interface. Several different kinds of request packets are sent, as a DHCP or BootP server may only respond to certain requests, depending on the server's configuration. Essentially, dhcp_probe mimics a BootP or DHCP client in a variety of possible states, attempting to provoke responses from servers.</p>
<p>After sending each request packet, dhcp_probe listens for responses. After filtering out responses that do not appear to be in response to the probe, and responses from known DHCP and BootP servers (identified by their IP source addresses and optionally by their Ethernet source addresses), it logs any responses from unknown servers.</p>
<p>Optionally, responses from unknown servers may also be written to a packet capture file.</p>
<p>Optionally, an external program may be called each time a response from an unknown server is received.</p>
<p>dhcp_probe may not be able to locate all DHCP and BootP servers; see LIMITATIONS below.</p>
<p>As DHCP broadcasts do not ordinarily cross IP routers, dhcp_probe will locate only servers that are attached to the same physical network as the interface specified on the command line. Although BootP Relay Agents running on this network may help the broadcasts cross IP routers, these agents typically are configured to convert the broadcasts to unicasts directed to only the well-known DHCP or BootP servers located on other physical networks. As a result, BootP Relay Agents will allow your the servers to receive the requests issued by dhcp_probe, but will not cause remote unknown servers to hear these requests. Therefore, if you have multiple physical networks, you may wish to run dhcp_probe on each of these networks to discover unknown DHCP and BootP servers on each of them.</p>
<p>dhcp_probe functions on a single Ethernet interface specified on the command line; it does not listen on multiple interfaces. However, if the host has multiple physical or logical interfaces, you may run an instance of dhcp_probe on each physical or logical interface. If your physical interface supports 802.1Q, you can use that to create a logical (untagged) interface on each VLAN, then run an instance of dhcp_probe on each logical (untagged) interface.</p>
<p>dhcp_probe is intended for use by a network administrator. Before running dhcp_probe on any network other than one for which you are responsible, contact that network's administrator to learn if it is acceptable for you to run this software on that network. Running this software on a network where you don't have permission to do so may violate that network's acceptable use policy.</p> <h2>AVAILABILITY</h2>
<p>dhcp_probe is a product of the Network Systems Group at Princeton University's Office of Information Technology, and is available from https://www.net.princeton.edu/software/dhcp_probe/</p>
<p>Presently the product builds and runs on Solaris 10 on SPARC with gcc. The program relies on the <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) and <b>libnet</b>(3) libraries.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-c</i><b> config_file</b></dt> 
<dd>Specifies the configuration file. If not specified, this defaults to <b>/etc/dhcp_probe.cf</b>. The configuration file is read at startup, and is re-read whenever a SIGHUP is received. See <b>dhcp_probe.cf</b>(5).</dd> 
<dt><b>-d</b><i> debuglevel</i></dt> 
<dd>Sets the <i>debuglevel</i> variable that controls the amount of debugging messages generated. If not specified, this defaults to 0 (no debugging). For a summary of the types of messages produced at each debug level, see DEBUG LEVELS below.</dd> 
<dt><b>-f</b></dt> 
<dd>Specifies that the program should not fork, but instead remain in the foreground. Only use this when you are starting the program manually for testing purposes. When in the foreground, any messages produced by the program are written to <i>stderr</i> instead of to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) or any <i>log_file</i> you might specify with the <b>-l</b> option.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a brief usage summary, then exit.</dd> 
<dt><b>-l</b><i> log_file</i></dt> 
<dd>Log messages to the specified file instead of to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3). (This option is ignored if you also specify the <b>-f</b> option, as that directs messages to <i>stderr</i>.) The log file is opened shortly after the program starts. It is closed and re-opened when the program receives a SIGUSR1 signal.</dd> 
<dt><b>-o</b><i> capture_file</i></dt> 
<dd>When a response packet is received from an unexpected server, write the packet to the specified file. The file is opened and truncated shortly after the program starts. It is closed and re-opened (and truncated) when the program receives a SIGUSR2 signal. The file is a <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) savefile, and may be read with any program that understands the pcap savefile format; e.g. <b>tcpdump</b>(1).</dd> 
<dt><b>-p</b><i> pid_file</i></dt> 
<dd>Specifies the file that will contain the program's processid. If not specified, this defaults to <b>/var/run/dhcp_probe.pid</b>. The <i>pid_file</i> is written shortly after the program starts, and is removed when the program exits under its own control.</dd> 
<dt><b>-Q</b><i> vlan_id</i></dt> 
<dd>Specifies that when the program constructs a packet to send, it should add an 802.1Q tag with the specified vlan_id. Valid values range from 0 to 4095. If not specified, the program does not add an 802.1Q tag to the packets it constructs. (The operating system or Ethernet driver may still do so.)</dd> 
<dt><b>-s</b><i> capture_bufsize</i></dt> 
<dd>Specifies the size of the buffer that will be used to capture all the responses (Ethernet frames) to a single request packet; responses which do not fit are silently dropped. The value is specified in bytes, and must fit into your host's range for an <i>int</i>; values outside that range may result in unpredictable results. If not specified, this defaults to 30280, which is enough for twenty maximum-size Ethernet frames (1514*20). Typical responses are Ethernet frames ranging from 342-590 bytes, so the default capture buffer size should hold over 50 of them.</dd> 
<dt><b>-T</b></dt> 
<dd>Enables the 'socket receive timeout' feature. On some platforms, dhcp_probe may ignore the <i>response_wait_time</i> (described in <b>dhcp_probe.cf</b>(5)), instead waiting forever for a response after it sends a probe packet. As per <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3), this is because the read timeout we pass to pcap_open_live() is not supported on all platforms. If you encounter this issue, try enabling our 'socket receive timeout' feature; it might help. Enabling this feature causes the program to also set a socket receive timeout on the socket underlying the pcap capture; we set this timeout to the <i>response_wait_time</i>. On some platforms, the program's socket receive timeout feature does not work; instead the program will report that it cannot set the receive timeout, and will exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the program's version number, then exit.</dd> 
<dt><i>-w</i><b> cwd</b></dt> 
<dd>Specifies the working directory; shortly after starting the program changes its current working directory to this. If not specified, this defaults to <i>/</i>.</dd> 
<dt><i>interface_name</i></dt> 
<dd>Specifies the name of the interface the program should use; this argument is required. This must be an Ethernet interface which is up. Typically this interface must also have an IP address assigned; specifying <b>do_not_lookup_enet_and_ip_addresses</b> in <b>dhcp_probe.cf</b>(5) may allow the program to operate on an interface which lacks an IP address.</dd>
</dl> <h2>OPERATION</h2>
<p>After initialization, the program enters its main event loop, in which it remains until you signal the program to exit with a SIGINT, SIGTERM, or SIGQUIT.</p>
<p>The main event loop (a.k.a. the &quot;probe cycle&quot;) consists of the following actions, repeated until the program receives a request to quit:</p> <dl> 
<dt>1.</dt> 
<dd>Handle any signals that have been received.</dd> 
<dt>2.</dt> 
<dd>Install a <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) filter to listen for UDP packets destined to the BootP client port (UDP port 68).</dd> 
<dt>3.</dt> 
<dd>Broadcast a DHCP or BootP request packet out the specified interface.</dd> 
<dt>4.</dt> 
<dd>Listen for <i>response_wait_time</i> milliseconds for any responses received by the <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) filter. (The <i>response_wait_time</i> defaults to 5000 milliseconds (5 seconds), and may be changed in the <i>dhcp_probe.cf</i>(5) file.) <p>Any responses that contains a bootp_chaddr field not equal to the chaddr used in the probe is ignored, as are any that have incorrect bootp_htype or bootp_hlen fields. These are not responses to our probe.</p> <p>Any responses from known DHCP and BootP servers are ignored. The IP source address for responses from each known server is declared using a <b>legal_server</b> statement in the <i>dhcp_probe.cf</i>(5) file. Any response with an IP source address that does not appear in a <b>legal_server</b> statement is treated as an unknown server.</p> <p>The Ethernet source address for responses from each known server is also optionaly declared using a <b>legal_server_ethersrc</b> statement in the <i>dhcp_probe.cf</i>(5) file. If at least one <b>legal_server_ethersrc</b> is specified, then any response with an Ethernet source address that does not appear in a <b>legal_server_ethersrc</b> statement is treated as an unknown server. If no <b>legal_server_ethersrc</b> statements appear, then the response's Ethernet source address is not checked. (The <b>legal_server_ethersrc</b> statement is considered experimental in versions 1.3.0 - 1.3.1, as it has received only limited testing.)</p> <p>For each response from an unknown server:</p> </dd> 
<dt>a)</dt> 
<dd>If the reponse packet contains a non-zero <b>yiaddr</b> field, and one or more <b>lease_network_of_concern</b> statements were specified, determine if the <b>yiaddr</b> value falls within any of the &quot;Lease Networks of Concern&quot;.</dd> 
<dt>a)</dt> 
<dd>Log a message showing the response packet's source IP and Ethernet addresses. If the response packet's yiaddr is non-zero and falls within a &quot;Lease Networks of Concern&quot;, the log message also reports that.</dd> 
<dt>b)</dt> 
<dd>If the <b>-o</b> option was specified, the packet is also written to a packet capture file.</dd> 
<dt>c)</dt> 
<dd>If an <i>alert_program_name</i> was specified in the <i>dhcp_probe.cf</i>(5) file, that program is executed, with the following arguments in order: the name of the calling program (e.g. <b>dhcp_probe</b>), the name of the interface on which the unexpected response packet was received, the IP source address of the packet, and the Ethernet source address of the packet. (We do not wait for the <i>alert_program_name</i> to complete; it runs in a child process.)</dd> 
<dt>d)</dt> 
<dd>If an <i>alert_program_name2</i> was specified in the <i>dhcp_probe.cf</i>(5) file, that program is executed, with the following required options: <pre>   -p the name of the calling program (e.g. dhcp_probe)
   -I the name of the interface on which the unexpected response packet was received
   -i the IP source address of the packet
   -m and the Ethernet source address of the packet</pre> If the response packet's yiaddr is non-zero and falls within a &quot;Lease Networks of Concern&quot;, the following optional options are also passed: <pre>   -y the non-zero yiaddr value</pre> (We do not wait for the <i>alert_program_name2</i> to complete; it runs in a child process.)</dd> 
<dt>5.</dt> 
<dd>Remove the <b><a href="/docs/linux/man/3-pcap/">pcap</a>(3)</b> filter installed earlier.</dd> 
<dt>6.</dt> 
<dd>If any signals have arrived requesting that we quit, exit gracefully.</dd> 
<dt>7.</dt> 
<dd>Repeat steps 2-6 for each flavor of DHCP and BootP request packet the program supports (see PACKET FLAVORS below).</dd> 
<dt>8.</dt> 
<dd>Handle any signals that have been received.</dd> 
<dt>9.</dt> 
<dd>Sleep for <i>cycle_time</i> seconds. (The <i>cycle_time</i> defaults to 300 seconds, and and may be changed in the <i>dhcp_probe.cf</i>(5) file.)</dd>
</dl> <p>The <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) filter the program installs normally does not specify that the interface should be placed into promiscuous mode (although it is possible the interface is already in promiscuous mode for some other reason). However, if in the <b>dhcp_probe.cf</b>(5) file you specify a <i>chaddr</i> or <i>ether_src</i> value other than the interface's actual hardware address, then the pcap filter <i>will</i> specify that the interface should be placed into promiscuous mode.</p>
<p>Although the filter used with <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) specifies only UDP packets destined to port <i>bootpc</i> should be collected, on systems where <i>bpf</i> isn't part of the kernel, <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) must implement <i>bpf</i> as part of the application. This can increase the number of packets that must be passed from the kernel to user space to be filtered. The program attempts to minimize the side-effects of this by removing the <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) filter when it isn't actually listening for responses. In particular, the filter is not installed during the time the program sleeps between each probe cycle (the <i>cycle_time</i>).</p>
<p>If you do specify an <i>alert_program_name</i>, take care that the program you specify is safe for a privileged user to run; it is executed with the same (i.e. root) privileges as the calling program.</p> <h2>PACKET FLAVORS</h2>
<p>No single request packet is likely to provoke a response from every possible BootP and DHCP server. Some servers may only response to either BootP, or DHCP, but not both. Some servers may be configured to only respond to a small set of known clients. Some DHCP servers will only provide leases to a small set of known clients, but may be willing to respond (negatively) to unknown clients that request a lease renewal on an inappropriate IP address. Therefore, dhcp_probe actually sends not one, but five different flavor request packets, in the hopes of provoking responses from a wider variety of unknown servers.</p>
<p>The packet flavors are:</p>
<dl> 
<dt>BOOTPREQUEST</dt> 
<dd>This packet is typical of a BootP client requesting an IP address. <p>It will typically provoke a BOOTPREPLY from a BootP server willing to respond to any BootP client. (BootP servers configured to only respond to a set of known clients may not respond.)</p> </dd> 
<dt>DHCPDISOVER (INIT)</dt> 
<dd>This packet is typical of a DHCP client in the INIT state. <p>The options field contains a DHCP Message Type specifying DHCPDISCOVER.</p> <p>The options field contains a DHCP Client Identifier, which is computed by prepending 0x'01' to the value of <i>chaddr</i>. (The value <i>chaddr</i> is specified in the <b>dhcp_probe.cf</b>(5) file, otherwise it defaults to the interface's Ethernet address.)</p> <p>This packet will typically provoke a DHCPOFFER from a DHCP server willing to respond to any DHCP client. (DHCP servers configured to only offer leases to a set of known clients may not respond.)</p> </dd> 
<dt>DHCPREQUEST (SELECTING):</dt> 
<dd>This packet is typical of a DHCP client in the SELECTING state; i.e. a client which has previously issued a DHCPDISCOVER, then received a DHCPOFFER from some DHCP server. <p>The options field contains a DHCP Message Type specifying DHCPREQUEST.</p> <p>The options field contains a DHCP Client Identifier, which is computed by prepending 0x'01' to the value of <i>chaddr</i>. (The value <i>chaddr</i> is specified in the <b>dhcp_probe.cf</b>(5) file, otherwise it defaults to the interface's Ethernet address.)</p> <p>The options field contains a DHCP Server Identifier specifying <i>server_id</i>, which should be an IP address that does not correspond to any valid DHCP Server Identifier on your network. (The value <i>server_id</i> is specified in the <b>dhcp_probe.cf</b>(5) file, otherwise it defaults to 10.254.254.254.)</p> <p>The options field contains a DHCP Requested IP Address specifying <i>client_ip_address</i>, which should be an IP address that does not correspond to any valid IP address on your network. (The value <i>client_ip_address</i> is specified in the <b>dhcp_probe.cf</b>(5) file, otherwise it defaults to 172.31.254.254.)</p> <p>This packet occassionally provokes a response from a broken DHCP server that fails to respect the DHCP Server Identifier option.</p> </dd> 
<dt>DHCPREQUEST (INIT-REBOOT):</dt> 
<dd>This packet is typical of a DHCP client in the INIT-REBOOT state; i.e. a client which has obtained a DHCP lease in the past, is bringing up its IP stack, and hopes to obtain (or extend) a DHCP lease on the same IP address as in the past. <p>The options field contains a DHCP Message Type specifying DHCPREQUEST.</p> <p>The options field contains a DHCP Client Identifier, which is computed by prepending 0x'01' to the value of <i>chaddr</i>. (The value <i>chaddr</i> is specified in the <b>dhcp_probe.cf</b>(5) file, otherwise it defaults to the interface's Ethernet address.)</p> <p>The options field contains a DHCP Requested IP Address specifying <i>client_ip_address</i>, which should be an IP address that does not correspond to any valid IP address on your network; ideally it should be one that is topologically inappropriate for your network. (The value <i>client_ip_address</i> is specified in the <b>dhcp_probe.cf</b>(5) file, otherwise it defaults to 172.31.254.254.)</p> <p>If the Requested IP Address option is topologically inappropriate for your network, this packet may provoke a DHCPNAK from any DHCP server that believes it is authoritative for the network's IP topology.</p> </dd> 
<dt>DHCPREQUEST (REBINDING)</dt> 
<dd>This packet is typical of a DHCP client in the REBINDING state; i.e. a client which has obtained a DHCP lease which is between its DHCP T2 and expiration time. <p>The options field contains a DHCP Message Type specifying DHCPREQUEST.</p> <p>The options field contains a DHCP Client Identifier, which is computed by prepending 0x'01' to the value of <i>chaddr</i>. (The value <i>chaddr</i> is specified in the <b>dhcp_probe.cf</b>(5) file, otherwise it defaults to the interface's Ethernet address.)</p> <p>The ciaddr field contains <i>client_ip_address</i>, which should be an IP address that does not correspond to any valid IP address on your network; ideally it should be one that is topologically inappropriate for your network. (The value <i>client_ip_address</i> is specified in the <b>dhcp_probe.cf</b>(5) file, otherwise it defaults to 172.31.254.254.)</p> <p>If the value of ciaddr is topologically inappropriate for your network, this packet will provoke a DHCPNAK from any DHCP server that believes it is authoritative for the network's IP topology.</p> </dd>
</dl>
<p>All the request packets sent by the program share the following common characteristics:</p> <p>Ethernet Header</p>
<p>destination: ff:ff:ff:ff:ff:ff
<br/>
source: <i>ether_src</i> from <i>dhcp_probe.cf</i>(5), else interface hardware address
<br/>
type: ETHERTYPE_IP (0x0800)</p>
<p>IP Header</p>
<p>version: 4
<br/>
header length: 5
<br/>
tos: 0
<br/>
total length: 328 (20-byte IP header + 8-byte UDP header + 300-byte BootP/DHCP payload)
<br/>
identifier: 1
<br/>
flags: 0
<br/>
fragment offset: 0
<br/>
ttl: 60
<br/>
protocol: IPPROTO_UDP (17)
<br/>
header checksum: (computed)
<br/>
source address: 0.0.0.0
<br/>
destination address: 255.255.255.255
<br/>
options: (none)</p>
<p>UDP Header</p>
<p>source port: PORT_BOOTPC (68)
<br/>
dest port: PORT_BOOTPS (67)
<br/>
checksum: (computed)</p>
<p>BootP/DHCP Payload</p>
<p>op: BOOTREQUEST (1)
<br/>
htype: HTYPE_ETHER (1)
<br/>
hlen: HLEN_ETHER (6)
<br/>
hops: 0
<br/>
xid: 1
<br/>
secs: 0
<br/>
flags: 0
<br/>
ciaddr: 0.0.0.0 (except for DHCPREQUEST (REBINDING) packets it is <i>client_ip_address</i> from <b>dhcp_probe.cf</b>(5), else 172.31.254.254)
<br/>
siaddr: 0.0.0.0
<br/>
giaddr: 0.0.0.0
<br/>
chaddr: <i>chaddr</i> from <i>dhcp_probe.cf</i>(5), else interface hardware address
<br/>
sname: (all 0's)
<br/>
file: (all 0's)
<br/>
options: RFC1048 cookie (0x63825363), possibly followed by DHCP options, followed by END option (0xFF), followed by PAD options (0x00) to bring the field to 64 bytes</p> <h2>MULTIPLE INTERFACES</h2>
<p>Although dhcp_probe only supports monitoring a single physical or logical interface, you may run an instance of the program on each physical or logical interface; each monitors a different network.</p>
<p>When running multiple copies of dhcp_probe, be sure to specify a different <i>pid_file</i> for each instance.</p>
<p>If you specify a <i>log_file</i> and/or a <i>capture_file</i>, be sure to specify a different one for each instance.</p>
<p>You may specify a different <i>config_file</i> for each instance. If you don't need to customize the settings in that file for each instance, you may use the same configuration file for all instances.</p>
<p>If you have multiple logical interfaces on the same VLAN on the same physical interface, or multiple logical IP networks on the same VLAN running on a single physical network, there is no need to run multiple instances of dhcp_probe to monitor each logical interface or logical network. A single instance of the program running on a physical interface or logical interface is sufficient to provoke any servers on that one VLAN on that physical (or logical) network that might be willing to respond.</p>
<p>If your physical interface supports 802.1Q, you can use a single physical interface to monitor multiple VLANs. Use your operating system to create a logical interface (on the same physical interface) for each VLAN. When frames arrive on the physical interface containing the 802.1Q tag you specified for the logical interface, your operating system is responsible for delivering those frames to the logical interface with the 802.1Q tag removed. (Some Ethernet drivers will retain the 802.1Q tag but change the VLAN ID to 0; we understand that format.) Run an instance of the program on each logical interface. If your operating system and network driver does not automatically add an 802.1Q header to the packets we transmit, you will also need to specify the -Q option to instruct the program to add an 802.1Q header to the packets it constructs. (If the operating system or network driver automatically adds the 802.1Q header to these packets, then specifying -Q will likely not do what you want. Selecting the wrong choice often means that the packets we construct will be transmitted incorrectly, or may be silently discarded by the operating system or the Ethernet switch.)</p> <h2>SIGNALS</h2>
<p>The program will respond to a number of signals:</p>
<dl> 
<dt><b>SIGUSR1</b></dt> 
<dd>If logging to a file, close and re-open it. If the program is in the middle of a probe cycle, handling the signal is deferred until the end of the cycle. (Has no effect if logging to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) or if the <b>-f</b> option was specified.)</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>If capturing to a file, close and re-open it. If the program is in the middle of a probe cycle, handling the signal is deferred until the end of the cycle. (Has no effect if the <b>-o</b> option was not specified.) <p>Because re-opening the capture file causes the file to be truncated and a new <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) header to be written to it, if you want to save the prior contents of the capture file, move the existing capture file aside before sending the signal.</p> </dd> 
<dt><b>SIGHUP</b></dt> 
<dd>Reread the configuration file. If the program is in the middle of a probe cycle, handling the signal is deferred until the end of the cycle.</dd> 
<dt><b>SIGTERM, SIGINT, SIGQUIT</b></dt> 
<dd>Exit gracefully. If the program is in the middle of a probe cycle, handling the signal is deferred until the program finishes sending and receiving responses for the current flavor request packet.</dd>
</dl> <h2>LEASE NETWORKS OF CONCERN</h2>
<p>Most rogue BootP/DHCP servers distribute private IP addresses to clients, or send DHCPNAK messages to legitimate clients. Some even more disruptive rogue BootP/DHCP servers may distribute IP addresses that fall within your own networks' IP ranges. The &quot;Lease Networks of Concern&quot; feature is intended to help you identify these particularly disruptive servers.</p>
<p>You may activate the feature by specifying the <b>lease_network_of_concern</b> statement in your configuration file. Use the statement multiple times to specify all your legitimate network ranges.</p>
<p>When a rogue BootP/DHCP server is detected, if the rogue's response packet contains a non-zero <b>yiaddr</b> value, the value is compared to the &quot;Lease Networks of Concern&quot; you specified. If the value falls within any of those network ranges, the message logged by <b>dhcp_probe</b> is extended to make note of this, and to report the <b>yiaddr</b> value. Furthermore, if you are using the <b>alert_program_name2</b> feature, the alert program is called with an extra <b>-y yiaddr</b> option so that alert program can take any additional action desired.</p> <h2>DEBUG LEVELS</h2>
<p>The program produces increasingly detailed output as the <i>debuglevel</i> increases. Under normal circumstances, you can run at <i>debuglevel</i> 0. Here's roughly what messages are added at each <i>debuglevel</i>.</p>
<dl> 
<dt>0</dt> 
<dd>Display the IP source (and Ethernet source) of each unexpected DHCP or BootP response packet. <p>Startup and shutdown notice.</p> <p>Non-fatal errors in the configuration file.</p> <p>Fatal errors.</p> </dd> 
<dt>1</dt> 
<dd>At startup, show some information about the program's configuration.</dd> 
<dt>2</dt> 
<dd>Show each time we start and finish (re-)reading the configuration file. <p>Show each time we close and re-open the logfile or capture file.</p> <p>Report on response packets that could not be parsed (e.g. truncated).</p> </dd> 
<dt>3</dt> 
<dd>Each time we (re-)read the configuration file, echo the information we obtain from it.</dd> 
<dt>7</dt> 
<dd>For each parsable response packet, show the Ethernet source and destination, the IP source and destination, and indicate when the IP source is a legal (known) server.</dd> 
<dt>11</dt> 
<dd>For each probe cycle, show when the cycle begins and ends, when we write a packet, and when we begin and end listening for response packets.</dd>
</dl> <h2>AUTHOR</h2>
<p>The program was written by Irwin Tillman of Princeton University's OIT Network Systems Group. It was written to run on Solaris, relying on the generally-available <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) and <b>libnet</b>(3) libraries.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/dhcp_probe.cf</b></dt> 
<dd>Configuration file read by the program. See <b>dhcp_probe.cf</b>(5). The name of this file can be overridden by a command-line option.</dd> 
<dt><b>/etc/dhcp_probe.pid</b></dt> 
<dd>Contains the program's processid. The name of this file can be overridden by a command-line option.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>dhcp_probe is not guaranteed to locate all unknown DHCP and BootP servers attached to a network. If a BootP server is configured so it only responds to certain clients (e.g. those with certain hardware addresses), it will not respond to the BOOTPREQUEST packet we sent. If a DHCP server is configured so it only responds to certain clients (e.g. those with certain hardware addresses or DHCP Client Identifiers), it will not respond to the packets we send that mimic DHCP clients in the INIT state. If a DHCP server is configured so it does not send DHCPNAK packets to clients requesting topologically-inappropriate IP addresses, it will not respond the packets we send that mimic DHCP clients in the INIT-REBOOT and REBINDING states.</p>
<p>The upshot is that it is possible that dhcp_probe will be unable to provoke some BootP and DHCP servers into responding at all.</p>
<p>Flushing out such servers can be extremely difficult. One approach is to capture all UDP/IP packet destined to the BootP client port which cross your network; since most of these packets are unicast at Layer 2, capturing is only effective if <i>all</i> such packets must pass by your capture device's Ethernet interface (e.g. the capture device is located at a network choke point, or the network does not involve any Layer 2 switching). Another approach is to do UDP port scanning for all devices listening on the BootP server port, and assume that those which are listening on that port are running a BootP or DHCP server.</p>
<p>Malicious BootP or DHCP servers that forge the IP source address (and possibly the Ethernet source address) of their responses to match the values specified by <b>legal_server</b> and <b>legal_server_ethersrc</b> statements will not be detected.</p>
<p>If the network contains any Ethernet switch which selectively filters (rather than floods) layer 2 broadcasts sent by DHCP/BootP clients, dhcp_probe will be unable to locate DHCP and BootP servers on the far side of that Ethernet switch. Such switches prevent the probe packets from reaching rogue DHCP/BootP servers. For example, some Cisco Nexus(R) switch/routers models configured to act as a network's IPv4 router and BootP Relay Agent may not flood such frames, instead delivering them only to the router's embedded BootP Relay Agent.</p> <h2>BUGS</h2>
<p>The packet capture buffer size is limited; if a single request packet provokes more responses than will fit into the buffer, those that do not fit are silently dropped, without any diagnostic indicating that the buffer was too small. You can adjust the size of the packet capture buffer size using the <b>-s</b><i> capture_bufsize</i> option.</p>
<p>We do not support non-Ethernet interfaces.</p>
<p>Because (re-)opening a packet capture file causes the file to be opened for writing (not appending), the contents of any existing packet capture file of the same name is lost when the program starts or receives a SIGUSR2 signal. If the file's previous contents should be preserved, move the old file aside before starting the program or sending it a SIGUSR2 signal. (This &quot;feature&quot; exists because opening a <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) savefile always involves writing a pcap header record to the start of the file, so pcap always opens the file using mode &quot;w&quot;.)</p>
<p>Because <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) opens the packet capture file with a simple <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) without checking to see if the file already exists, dhcp_probe may be tricked into overwriting or corrupting an existing file. As dhcp_probe is run with root privileges, this is a serious concern. To avoid this problem, if you use the <b>-o</b> option, ensure that the directory that will contain the capture file is writable only by root.</p>
<p>The packet capture file that is written is unparseable after the first packet. E.g. if read with <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8), it reports: <i>tcpdump: pcap_loop: truncated dump file</i>.</p>
<p>On platforms where <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) is unable to support the <i>timeout</i> argument to <i>pcap_open_live</i>, the program may not reliably detect responses from DHCP and BootP servers, or may not function at all.</p> <h2>SEE ALSO</h2>
<p><b>dhcp_probe.cf</b>(5)</p>
<dl> 
<dt><b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3)</dt> 
<dd>(a.k.a. libpcap, a packet capture library), available from http://www.tcpdump.org. (An older version is available from ftp://ftp.ee.lbl.gov/libpcap.tar.Z.)</dd> 
<dt><b>libnet</b>(3)</dt> 
<dd>(a.k.a libwrite, a packet writing library), available from http://www.packetfactory.net/libnet</dd>
</dl> <h2>TRADEMARKS</h2>
<dl> 
<dt>Cisco Nexus(R) is a trademark of Cisco Systems.</dt> 

</dl>
