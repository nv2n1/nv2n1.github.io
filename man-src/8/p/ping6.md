---
title: "ping6(8)"
name: "ping6"
section: "8"
letter: "p"
url: "/docs/linux/man/8-ping6/"
description: "ping – send ICMP ECHO_REQUEST to network hosts"
---

<p>ping – send ICMP ECHO_REQUEST to network hosts</p> <h2>SYNOPSIS</h2>
<pre><code>ping [-aAbBdCDfhHLnOqrRUvV346] [-c count] [-e identifier] [-F flowlabel] [-i interval] [-I interface] [-l preload] [-m mark] [-M pmtudisc_option] [-N nodeinfo_option] [-w deadline] [-W timeout] [-p pattern] [-Q tos] [-s packetsize] [-S sndbuf] [-t ttl] [-T timestamp option] [hop...] {destination}</code></pre><h2>DESCRIPTION</h2>
<p><b>ping</b> uses the ICMP protocol's mandatory ECHO_REQUEST datagram to elicit an ICMP ECHO_RESPONSE from a host or gateway. ECHO_REQUEST datagrams (“pings”) have an IP and ICMP header, followed by a struct timeval and then an arbitrary number of “pad” bytes used to fill out the packet.</p>
<p><b>ping</b> works with both IPv4 and IPv6. Using only one of them explicitly can be enforced by specifying <b>-4</b> or <b>-6</b>.</p>
<p><b>ping</b> can also send IPv6 Node Information Queries (RFC4620). Intermediate <i>hop</i>s may not be allowed, because IPv6 source routing was deprecated (RFC5095).</p> <h2>OPTIONS</h2>
<p><b>-3</b></p>
<p>RTT precision (do not round up the result time).</p>
<p><b>-4</b></p>
<p>Use IPv4 only.</p>
<p><b>-6</b></p>
<p>Use IPv6 only.</p>
<p><b>-a</b></p>
<p>Audible ping.</p>
<p><b>-A</b></p>
<p>Adaptive ping. Interpacket interval adapts to round-trip time, so that effectively not more than one (or more, if preload is set) unanswered probe is present in the network. The default interval is 2 ms, for more info see option <b>-i</b>. On networks with low RTT this mode is essentially equivalent to flood mode.</p>
<p><b>-b</b></p>
<p>Allow pinging a broadcast address.</p>
<p><b>-B</b></p>
<p>Do not allow <b>ping</b> to change source address of probes. The address is bound to one selected when <b>ping</b> starts.</p>
<p><b>-c</b> <i>count</i></p>
<p>Stop after sending <i>count</i> ECHO_REQUEST packets. With <i>deadline</i> option, <b>ping</b> waits for <i>count</i> ECHO_REPLY packets, until the timeout expires.</p>
<p><b>-C</b></p>
<p>Call connect() syscall on socket creation.</p>
<p><b>-d</b></p>
<p>Set the SO_DEBUG option on the socket being used. Essentially, this socket option is not used by Linux kernel.</p>
<p><b>-D</b></p>
<p>Print timestamp (unix time + microseconds as in gettimeofday) before each line.</p>
<p><b>-e</b> <i>identifier</i></p>
<p>Set the identification field of ECHO_REQUEST. Value 0 implies using <i>raw socket</i> (not supported on <i>ICMP datagram socket</i>). The value of the field may be printed with <b>-v</b> option.</p>
<p><b>-f</b></p>
<p>Flood ping. For every ECHO_REQUEST sent a period “.” is printed, while for every ECHO_REPLY received a backspace is printed. This provides a rapid display of how many packets are being dropped. If interval is not given, it sets interval to zero and outputs packets as fast as they come back or one hundred times per second, whichever is more. Only the super-user may use this option with zero interval.</p>
<p><b>-F</b> <i>flow label</i></p>
<p>IPv6 only. Allocate and set 20 bit flow label (in hex) on echo request packets. If value is zero, kernel allocates random flow label.</p>
<p><b>-h</b></p>
<p>Show help.</p>
<p><b>-H</b></p>
<p>Force DNS name resolution for the output. Useful for numeric destination, or <b>-f</b> option, which by default do not perform it. It can also help to workaround DNS resolution problems. Override previously defined <b>-n</b> option. See also <i>IPUTILS_PING_PTR_LOOKUP</i> environment variable.</p>
<p><b>-i</b> <i>interval</i></p>
<p>Wait <i>interval</i> seconds between sending each packet. Real number allowed with dot as a decimal separator (regardless locale setup). The default is to wait for one second between each packet normally, or not to wait in flood mode. Only super-user may set interval to values less than 2 ms. Broadcast and multicast ping have even higher limitation for regular user: minimum is 1 sec.</p>
<p><b>-I</b> <i>interface</i></p>
<p><i>interface</i> is either an address, an interface name or a VRF name. If <i>interface</i> is an address, it sets source address to specified interface address. If <i>interface</i> is an interface name, it sets source interface to specified interface. If <i>interface</i> is a VRF name, each packet is routed using the corresponding routing table; in this case, the <b>-I</b> option can be repeated to specify a source address. NOTE: For IPv6, when doing ping to a link-local scope address, link specification (by the '%'-notation in <i>destination</i>, or by this option) can be used but it is no longer required.</p>
<p><b>-l</b> <i>preload</i></p>
<p>If <i>preload</i> is specified, <b>ping</b> sends that many packets not waiting for reply. Only the super-user may select preload more than 3.</p>
<p><b>-L</b></p>
<p>Suppress loopback of multicast packets. This flag only applies if the ping destination is a multicast address.</p>
<p><b>-m</b> <i>mark</i></p>
<p>use <i>mark</i> to tag the packets going out. This is useful for variety of reasons within the kernel such as using policy routing to select specific outbound processing. CAP_NET_ADMIN or CAP_NET_RAW (since Linux 5.17) capability is required, see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
<p><b>-M</b> <i>pmtudisc_opt</i></p>
<p>Select Path MTU Discovery strategy. <i>pmtudisc_option</i> may be either <i>do</i> (set DF flag but subject to PMTU checks by kernel, packets too large will be rejected), <i>want</i> (do PMTU discovery, fragment locally when packet size is large), <i>probe</i> (set DF flag and bypass PMTU checks, useful for probing), or <i>dont</i> (do not set DF flag).</p>
<p><b>-N</b> <i>nodeinfo_option</i></p>
<p>IPv6 only. Send IPv6 Node Information Queries (RFC4620), instead of Echo Request. CAP_NET_RAW capability is required.</p><p><b>help</b></p>
<p>Show help for NI support.</p>
<p><b>name</b></p>
<p>Queries for Node Names.</p>
<p><b>ipv6</b></p>
<p>Queries for IPv6 Addresses. There are several IPv6 specific flags.</p><p><b>ipv6-global</b></p>
<p>Request IPv6 global-scope addresses.</p>
<p><b>ipv6-sitelocal</b></p>
<p>Request IPv6 site-local addresses.</p>
<p><b>ipv6-linklocal</b></p>
<p>Request IPv6 link-local addresses.</p>
<p><b>ipv6-all</b></p>
<p>Request IPv6 addresses on other interfaces.</p> <p><b>ipv4</b></p>
<p>Queries for IPv4 Addresses. There is one IPv4 specific flag.</p><p><b>ipv4-all</b></p>
<p>Request IPv4 addresses on other interfaces.</p> <p><b>subject-ipv6=</b><i>ipv6addr</i></p>
<p>IPv6 subject address.</p>
<p><b>subject-ipv4=</b><i>ipv4addr</i></p>
<p>IPv4 subject address.</p>
<p><b>subject-name=</b><i>nodename</i></p>
<p>Subject name. If it contains more than one dot, fully-qualified domain name is assumed.</p>
<p><b>subject-fqdn=</b><i>nodename</i></p>
<p>Subject name. Fully-qualified domain name is always assumed.</p> <p><b>-n</b></p>
<p>Numeric output only. No attempt will be made to lookup symbolic names for host addresses (no reverse DNS resolution). This is the default for numeric destination or <b>-f</b> option. Override previously defined <b>-H</b> option. See also <i>IPUTILS_PING_PTR_LOOKUP</i> environment variable.</p>
<p><b>-O</b></p>
<p>Report outstanding ICMP ECHO reply before sending next packet. This is useful together with the timestamp <b>-D</b> to log output to a diagnostic file and search for missing answers.</p>
<p><b>-p</b> <i>pattern</i></p>
<p>You may specify up to 16 “pad” bytes to fill out the packet you send. This is useful for diagnosing data-dependent problems in a network. For example, <b>-p ff</b> will cause the sent packet to be filled with all ones.</p>
<p><b>-q</b></p>
<p>Quiet output. Nothing is displayed except the summary lines at startup time and when finished.</p>
<p><b>-Q</b> <i>tos</i></p>
<p>Set Quality of Service -related bits in ICMP datagrams. <i>tos</i> can be decimal (<b>ping</b> only) or hex number.</p><p>In RFC2474, these fields are interpreted as 8-bit Differentiated Services (DS), consisting of: bits 0-1 (2 lowest bits) of separate data, and bits 2-7 (highest 6 bits) of Differentiated Services Codepoint (DSCP). In RFC2481 and RFC3168, bits 0-1 are used for ECN.</p>
<p>Historically (RFC1349, obsoleted by RFC2474), these were interpreted as: bit 0 (lowest bit) for reserved (currently being redefined as congestion control), 1-4 for Type of Service and bits 5-7 (highest bits) for Precedence.</p> <p><b>-r</b></p>
<p>Bypass the normal routing tables and send directly to a host on an attached interface. If the host is not on a directly-attached network, an error is returned. This option can be used to ping a local host through an interface that has no route through it provided the option <b>-I</b> is also used.</p>
<p><b>-R</b></p>
<p><b>ping</b> only. Record route. Includes the RECORD_ROUTE option in the ECHO_REQUEST packet and displays the route buffer on returned packets. Note that the IP header is only large enough for nine such routes. Many hosts ignore or discard this option.</p>
<p><b>-s</b> <i>packetsize</i></p>
<p>Specifies the number of data bytes to be sent. The default is 56, which translates into 64 ICMP data bytes when combined with the 8 bytes of ICMP header data. The maximum allowed value is 65507 for IPv4 (65467 when <b>-R</b> or <b>-T</b> or Intermediate <i>hop</i>s) or 65527 for IPv6, but most systems limit this to a smaller, system-dependent number.</p>
<p><b>-S</b> <i>sndbuf</i></p>
<p>Set socket sndbuf. If not specified, it is selected to buffer not more than one packet.</p>
<p><b>-t</b> <i>ttl</i></p>
<p><b>ping</b> only. Set the IP Time to Live.</p>
<p><b>-T</b> <i>timestamp option</i></p>
<p>Set special IP timestamp options. <i>timestamp option</i> may be either <i>tsonly</i> (only timestamps), <i>tsandaddr</i> (timestamps and addresses) or <i>tsprespec host1 [host2 [host3 [host4]]]</i> (timestamp prespecified hops).</p>
<p><b>-U</b></p>
<p>Print full user-to-user latency (the old behaviour). Normally <b>ping</b> prints network round trip time, which can be different f.e. due to DNS failures.</p>
<p><b>-v</b></p>
<p>Verbose output. Do not suppress DUP replies when pinging multicast address.</p>
<p><b>-V</b></p>
<p>Show version and exit.</p>
<p><b>-w</b> <i>deadline</i></p>
<p>Specify a timeout, in seconds, before <b>ping</b> exits regardless of how many packets have been sent or received. In this case <b>ping</b> does not stop after <i>count</i> packet are sent, it waits either for <i>deadline</i> expire or until <i>count</i> probes are answered or for some error notification from network.</p>
<p><b>-W</b> <i>timeout</i></p>
<p>Time to wait for a response, in seconds. The option affects only timeout in absence of any responses, otherwise <b>ping</b> waits for two RTTs. Real number allowed with dot as a decimal separator (regardless locale setup). 0 means infinite timeout.</p>
<p>When using <b>ping</b> for fault isolation, it should first be run on the local host, to verify that the local network interface is up and running. Then, hosts and gateways further and further away should be “pinged”. Round-trip times and packet loss statistics are computed. If duplicate packets are received, they are not included in the packet loss calculation, although the round trip time of these packets is used in calculating the minimum/average/maximum/mdev round-trip time numbers.</p>
<p>Population standard deviation (mdev), essentially an average of how far each ping RTT is from the mean RTT. The higher mdev is, the more variable the RTT is (over time). With a high RTT variability, you will have speed issues with bulk transfers (they will take longer than is strictly speaking necessary, as the variability will eventually cause the sender to wait for ACKs) and you will have middling to poor VoIP quality.</p>
<p>When the specified number of packets have been sent (and received) or if the program is terminated with a SIGINT, a brief summary is displayed. Shorter current statistics can be obtained without termination of process with signal SIGQUIT.</p>
<p>This program is intended for use in network testing, measurement and management. Because of the load it can impose on the network, it is unwise to use <b>ping</b> during normal operations or from automated scripts.</p> <h2>ENVIRONMENT</h2>
<p><i>IPUTILS_PING_PTR_LOOKUP</i> environment variable set to 0 disable reverse DNS resolution (PTR lookup) by default. It will be overrided by <b>-H</b> or <b>-n</b> option.</p> <h2>EXIT STATUS</h2>
<p>If <b>ping</b> does not receive any reply packets at all it will exit with code 1. If a packet <i>count</i> and <i>deadline</i> are both specified, and fewer than <i>count</i> packets are received by the time the <i>deadline</i> has arrived, it will also exit with code 1. On other error it exits with code 2. Otherwise it exits with code 0. This makes it possible to use the exit code to see if a host is alive or not.</p> <h2>IPV6 LINK-LOCAL DESTINATIONS</h2>
<p>For IPv6, when the destination address has link-local scope and <b>ping</b> is using <i>ICMP datagram sockets</i>, the output interface must be specified. When <b>ping</b> is using <i>raw sockets</i>, it is not strictly necessary to specify the output interface but it should be done to avoid ambiguity when there are multiple possible output interfaces.</p>
<p>There are two ways to specify the output interface:</p>
<p>• using the <i>% notation</i></p>
<p>The destination address is postfixed with <i>%</i> and the output interface name or ifindex, for example:</p><p><b>ping fe80::5054:ff:fe70:67bc%eth0</b></p>
<p><b>ping fe80::5054:ff:fe70:67bc%2</b></p> <p>• using the <i>-I option</i></p>
<p>When using <i>ICMP datagram sockets</i>, this method is supported since the following kernel versions: 5.17, 5.15.19, 5.10.96, 5.4.176, 4.19.228, 4.14.265. Also it is not supported on musl libc.</p> <h2>ICMP PACKET DETAILS</h2>
<p>An IP header without options is 20 bytes. An ICMP ECHO_REQUEST packet contains an additional 8 bytes worth of ICMP header followed by an arbitrary amount of data. When a <i>packetsize</i> is given, this indicates the size of this extra piece of data (the default is 56). Thus the amount of data received inside of an IP packet of type ICMP ECHO_REPLY will always be 8 bytes more than the requested data space (the ICMP header).</p>
<p>If the data space is at least of size of struct timeval <b>ping</b> uses the beginning bytes of this space to include a timestamp which it uses in the computation of round trip times. If the data space is shorter, no round trip times are given.</p> <h2>DUPLICATE AND DAMAGED PACKETS</h2>
<p><b>ping</b> will report duplicate and damaged packets. Duplicate packets should never occur, and seem to be caused by inappropriate link-level retransmissions. Duplicates may occur in many situations and are rarely (if ever) a good sign, although the presence of low levels of duplicates may not always be cause for alarm.</p>
<p>Damaged packets are obviously serious cause for alarm and often indicate broken hardware somewhere in the <b>ping</b> packet's path (in the network or in the hosts).</p> <h2>ID COLLISIONS</h2>
<p>Unlike TCP and UDP, which use port to uniquely identify the recipient to deliver data, ICMP uses identifier field (ID) for identification. Therefore, if on the same machine, at the same time, two ping processes use the same ID, echo reply can be delivered to a wrong recipient. This is a known problem due to the limited size of the 16-bit ID field. That is a historical limitation of the protocol that cannot be fixed at the moment unless we encode an ID into the ping packet payload. <b>ping</b> prints <i>DIFFERENT ADDRESS</i> error and packet loss is negative.</p>
<p><b>ping</b> uses PID to get unique number. The default value of <i>/proc/sys/kernel/pid_max</i> is 32768. On the systems that use ping heavily and with <i>pid_max</i> greater than 65535 collisions are bound to happen.</p> <h2>TRYING DIFFERENT DATA PATTERNS</h2>
<p>The (inter)network layer should never treat packets differently depending on the data contained in the data portion. Unfortunately, data-dependent problems have been known to sneak into networks and remain undetected for long periods of time. In many cases the particular pattern that will have problems is something that doesn't have sufficient “transitions”, such as all ones or all zeros, or a pattern right at the edge, such as almost all zeros. It isn't necessarily enough to specify a data pattern of all zeros (for example) on the command line because the pattern that is of interest is at the data link level, and the relationship between what you type and what the controllers transmit can be complicated.</p>
<p>This means that if you have a data-dependent problem you will probably have to do a lot of testing to find it. If you are lucky, you may manage to find a file that either can't be sent across your network or that takes much longer to transfer than other similar length files. You can then examine this file for repeated patterns that you can test using the <b>-p</b> option of <b>ping</b>.</p> <h2>TTL DETAILS</h2>
<p>The TTL value of an IP packet represents the maximum number of IP routers that the packet can go through before being thrown away. In current practice you can expect each router in the Internet to decrement the TTL field by exactly one.</p>
<p>The TTL field for TCP packets may take various values. The maximum possible value of this field is 255, a recommended initial value is 64. For more information, see the TCP/Lower-Level Interface section of RFC9293.</p>
<p>In normal operation <b>ping</b> prints the TTL value from the packet it receives. When a remote system receives a ping packet, it can do one of three things with the TTL field in its response:</p>

<p>• Not change it; this is what Berkeley Unix systems did before the 4.3BSD Tahoe release. In this case the TTL value in the received packet will be 255 minus the number of routers in the round-trip path.</p>

<p>• Set it to 255; this is what current Berkeley Unix systems do. In this case the TTL value in the received packet will be 255 minus the number of routers in the path <b>from</b> the remote system <b>to</b> the <b>ping</b>ing host.</p>

<p>• Set it to some other value. Some machines use the same value for ICMP packets that they use for TCP packets, for example either 30 or 60. Others may use completely wild values.</p> <h2>BUGS</h2>
<p>• Many Hosts and Gateways ignore the RECORD_ROUTE option.</p>

<p>• The maximum IP header length is too small for options like RECORD_ROUTE to be completely useful. There's not much that can be done about this, however.</p>

<p>• Flood pinging is not recommended in general, and flood pinging the broadcast address should only be done under very controlled conditions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8).</p> <h2>HISTORY</h2>
<p>The <b>ping</b> command appeared in 4.3BSD.</p>
<p>The version described here is its descendant specific to Linux.</p>
<p>As of version s20150815, the <b>ping6</b> binary doesn't exist anymore. It has been merged into <b>ping</b>. Creating a symlink named <b>ping6</b> pointing to <b>ping</b> will result in the same functionality as before.</p> <h2>SECURITY</h2>
<p><b>ping</b> requires CAP_NET_RAW capability to be executed 1) if the program is used for non-echo queries (see <b>-N</b> option) or when the identification field set to 0 for ECHO_REQUEST (see <b>-e</b>), or 2) if kernel does not support ICMP datagram sockets, or 3) if the user is not allowed to create an ICMP echo socket. The program may be used as set-uid root.</p> <h2>AVAILABILITY</h2>
<p><b>ping</b> is part of <i>iputils</i> package.</p>
