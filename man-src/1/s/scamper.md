---
title: "scamper(1)"
name: "scamper"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scamper/"
description: "scamper – parallel Internet measurement utility"
---

<p><code>scamper</code> – parallel Internet measurement utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>scamper</code></td> <td>[<code>-?Dv</code>] [<code>-c</code> <var>command</var>] [<code>-p</code> <var>pps</var>] [<code>-w</code> <var>window</var>] [<code>-M</code> <var>monitorname</var>] [<code>-l</code> <var>listname</var>] [<code>-L</code> <var>listid</var>] [<code>-C</code> <var>cycleid</var>] [<code>-o</code> <var>outfile</var>] [<code>-F</code> <var>firewall</var>] [<code>-n</code> <var>nameserver</var>] [<code>-d</code> <var>debugfile</var>] [<code>-e</code> <var>pidfile</var>] [<code>-O</code> <var>options</var>] [<code>-i</code> <var>IPs</var> | <code>-I</code> <var>cmds</var> | <code>-f</code> <var>file</var> | <code>-P</code> <var>[ip:]port</var> | <code>-R</code> <var>name:port</var> | <code>-U</code> <var>unix-dom</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>scamper</code> utility provides the ability to execute Internet measurement techniques to IPv4 and IPv6 addresses, in parallel, to fill a specified packets-per-second rate. Currently, <code>scamper</code> supports the well-known traceroute and ping techniques, DNS, as well as MDA traceroute, alias resolution, some parts of tbit, sting, and neighbour discovery.</p>
<p><code>scamper</code> has five modes of operation. First, <code>scamper</code> can be supplied a list of one or more addresses on the command line with the <code>-i</code> option. <code>scamper</code> will then execute a command with each of the supplied addresses, in parallel, and output the results as each task completes. Second, <code>scamper</code> can be supplied a list of one or more addresses in a listfile, one address per line, using the <code>-f</code> option. Third, <code>scamper</code> can be supplied a list of one or more complete commands on the command line with the <code>-I</code> option. Fourth, <code>scamper</code> can be instructed to listen on an IP address and port specified with the <code>-P</code> option, or on a unix domain socket specified with the <code>-U</code> option, where it can take commands dynamically. Finally, <code>scamper</code> can be instructed to connect to a remote host and port specified with the <code>-R</code> option, where it will be supplied with commands dynamically.</p>
<p>For most modules, <code>scamper</code> must be run as root.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-v</code></dt> 
<dd>causes <code>scamper</code> to output version information and exit.</dd> 
<dt><code>-D</code></dt> 
<dd>With this option set, <code>scamper</code> will detach and become a daemon. Use with the <code>-P</code> or <code>-U</code> options.</dd> 
<dt><code>-c</code> <var>command</var></dt> 
<dd>specifies the command for <code>scamper</code> to use by default. The current choices for this option are: <ul> <li><b>dealias:</b> use Ally, Mercator, or Radargun-style probing to infer which IP addresses belong to the same system.</li> <li><b>host:</b> issue simple DNS queries to a domain name server.</li> <li><b>neighbourdisc:</b> issue an IPv4 ARP or IPv6 Neighbour discovery query to determine the layer-2 address of an IP address on the same network.</li> <li><b>ping:</b> conduct simple delay measurements with various probe types.</li> <li><b>trace:</b> conduct classic and Paris-style traceroute probing, which infers a single path towards a destination.</li> <li><b>tracelb:</b> use the multipath discovery algorithm (MDA) to infer the presence of load-balanced paths towards a destination.</li> <li><b>sniff:</b> capture a subset of packets arriving at the host using a subset of tcpdump-style filter expressions.</li> <li><b>sting:</b> use the sting method to infer one-way packet loss with a TCP receiver.</li> <li><b>tbit:</b> use techniques from the TCP behavior inference tool (TBIT) to infer properties of a TCP receiver.</li> </ul> <code>scamper</code> uses trace by default. The options for each of these commands are documented in their own sections of this manual page.</dd> 
<dt><code>-p</code> <var>pps</var></dt> 
<dd>specifies the target packets-per-second rate for <code>scamper</code> to reach. By default, this value is 20.</dd> 
<dt><code>-w</code> <var>window</var></dt> 
<dd>specifies the maximum number of tasks that may be probed in parallel. A value of zero places no upper limit. By default, zero is used.</dd> 
<dt><code>-M</code> <var>monitorname</var></dt> 
<dd>specifies the canonical name of machine where <code>scamper</code> is run. This value is used when recording the output in a warts output file.</dd> 
<dt><code>-l</code> <var>listname</var></dt> 
<dd>specifies the name of the list when run from the command line. This value is used when recording the output in a warts output file.</dd> 
<dt><code>-L</code> <var>listid</var></dt> 
<dd>specifies the numerical id of the list when run from the command line. This value is used when recording the output in a warts output file.</dd> 
<dt><code>-C</code> <var>cycleid</var></dt> 
<dd>specifies the numerical cycle id to begin with when run from the command line. This value is used when recording the output in a warts output file.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>specifies the default output file to write measurement results to. By default, stdout is used.</dd> 
<dt><code>-F</code> <var>firewall</var></dt> 
<dd>specifies that <code>scamper</code> may use the firewall in measurements that require it (tbit and sting). <code>scamper</code> supports two firewall types: IPFW, and PF. To use the IPFW firewall, pass ipfw:&lt;start&gt;-&lt;end&gt;, where &lt;start&gt; is the first rule <code>scamper</code> can use, and &lt;end&gt; is the last. To use the PF firewall, pass pf:&lt;anchor&gt;:&lt;num&gt;, where &lt;anchor&gt; is the anchor for <code>scamper</code> to use, and &lt;num&gt; specifies the number of rules <code>scamper</code> is allowed to use.</dd> 
<dt><code>-n</code> <var>nameserver</var></dt> 
<dd>specifies the nameserver for <code>scamper</code> to use. By default, <code>scamper</code> uses the first nameserver specified in /etc/resolv.conf</dd> 
<dt><code>-d</code> <var>debugfile</var></dt> 
<dd>specifies a filename to write debugging messages to. By default, no debugfile is used, though debugging output is sent to stderr if scamper is built for debugging.</dd> 
<dt><code>-e</code> <var>pidfile</var></dt> 
<dd>specifies a file to write scamper's process ID to. If scamper is built with privilege separation, the ID of the unprivileged process is written.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows scamper's behaviour to be further tailored. The options are case insensitive. The current choices for this option are: <ul> <li><b>text:</b> output results in plain text. Suitable for interactive use.</li> <li><b>warts:</b> output results in warts format. Suitable for archiving measurement results and for use by researchers as it records details that cannot be easily represented with the text option.</li> <li><b>json:</b> output results in json format. Suitable for processing measurement results with a scripting language. A better approach is to output results in warts format, and to use sc_warts2json(1).</li> <li><b>planetlab:</b> tell scamper it is running on a planetlab system. Necessary to use planetlab's safe raw sockets.</li> <li><b>rawtcp:</b> tell scamper to use IPPROTO_RAW socket to send IPv4 TCP probes, rather than a datalink socket.</li> <li><b>ICMP-rxerr:</b> tell scamper to use IP_RECVERR or IPV6_RECVERR to receive ICMP responses, rather than raw sockets. This is useful on Linux systems that have these sockets, and scamper does not have the permissions to obtain a raw socket. This option currently only works with the trace command.</li> <li><b>select:</b> tell scamper to use <a href="/docs/linux/man/2-select/">select</a>(2) rather than <a href="/docs/linux/man/2-poll/">poll</a>(2)</li> <li><b>kqueue:</b> tell scamper to use <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) rather than <a href="/docs/linux/man/2-poll/">poll</a>(2) on systems where <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) is available.</li> <li><b>epoll:</b> tell scamper to use <a href="/docs/linux/man/7-epoll/">epoll</a>(7) rather than <a href="/docs/linux/man/2-poll/">poll</a>(2) on systems where <a href="/docs/linux/man/7-epoll/">epoll</a>(7) is available.</li> <li><b>tsps:</b> the input file consists of a sequence of IP addresses for pre-specified IP timestamps.</li> <li><b>cmdfile:</b> the input file consists of complete commands.</li> <li><b>noinitndc:</b> do not initialise the neighbour discovery cache.</li> <li><b>outcopy:</b> write a copy of all data written by scamper with the default output method.</li> <li><b>debugfileappend:</b> append to the debugfile specified with the <code>-d</code> option. The default is to truncate the debugfile.</li> <li><b>notls-remote:</b> do not use TLS when establishing a connection with the remove controller specified with the <code>-R</code> option.</li> <li><b>notls:</b> do not use TLS anywhere in scamper, including tbit.</li> </ul> </dd> 
<dt><code>-i</code> <var>IP 1..N</var></dt> 
<dd>specifies a list of one or more addresses to probe, on the command line, using the command specified with the <code>-c</code> option.</dd> 
<dt><code>-f</code> <var>listfile</var></dt> 
<dd>specifies the input file to read for target addresses, one per line, and uses the command specified with the <code>-c</code> option on each.</dd> 
<dt><code>-I</code> <var>cmds</var></dt> 
<dd>specifies a list of one or more complete commands, including target addresses, for scamper to execute.</dd> 
<dt><code>-P</code> <var>[ip:]port</var></dt> 
<dd>specifies that <code>scamper</code> provide a control socket listening on the specified IP address and port on the local host. If an IP address is not specified, <code>scamper</code> will bind to the port specified on the loopback address.</dd> 
<dt><code>-R</code> <var>name:port</var></dt> 
<dd>specifies that <code>scamper</code> connects to a specified remote host and port to receive commands.</dd> 
<dt><code>-U</code> <var>unix domain socket</var></dt> 
<dd>specifies that <code>scamper</code> provide a control socket listening on the specified socket in the unix domain.</dd>
</dl> <h2>TRACE OPTIONS</h2>
<p>The trace command is used for conducting classic and Paris-style traceroute probing, which infers a single path towards a destination. The following variations of the <a href="/docs/linux/man/8-traceroute/">traceroute</a>(8) options are available:</p>
<p>trace [<code>-MQT</code>] [<code>-c</code> <var>confidence</var>] [<code>-d</code> <var>dport</var>] [<code>-f</code> <var>firsthop</var>] [<code>-g</code> <var>gaplimit</var>] [<code>-G</code> <var>gapaction</var>] [<code>-l</code> <var>loops</var>] [<code>-m</code> <var>maxttl</var>] [<code>-N</code> <var>squeries</var>] [<code>-o</code> <var>offset</var>] [<code>-O</code> <var>option</var>] [<code>-p</code> <var>payload</var>] [<code>-P</code> <var>method</var>] [<code>-q</code> <var>attempts</var>] [<code>-r</code> <var>rtraddr</var>] [<code>-s</code> <var>sport</var>] [<code>-S</code> <var>srcaddr</var>] [<code>-t</code> <var>tos</var>] [<code>-U</code> <var>userid</var>] [<code>-w</code> <var>wait</var>] [<code>-W</code> <var>wait-probe</var>] [<code>-z</code> <var>gss-entry</var>] [<code>-Z</code> <var>lss-name</var>]</p>
<dl> 
<dt><code>-c</code> <var>confidence</var></dt> 
<dd>specifies that a hop should be probed to a specified confidence level (95% or 99%) to be sure the trace has seen all interfaces that will reply for that hop.</dd> 
<dt><code>-d</code> <var>dport</var></dt> 
<dd>specifies the base destination port value to use for UDP-based and TCP-based traceroute methods. For ICMP-Paris, this option sets the ICMP checksum value.</dd> 
<dt><code>-f</code> <var>firsthop</var></dt> 
<dd>specifies the TTL or HLIM value to begin probing with. By default, a first hop of one is used.</dd> 
<dt><code>-g</code> <var>gaplimit</var></dt> 
<dd>specifies the number of unresponsive hops permitted until a check is made to see if the destination will respond. By default, a gap limit of 5 hops is used. Setting the gap limit to 0 disables the gap limit, but doing this is not recommended.</dd> 
<dt><code>-G</code> <var>gapaction</var></dt> 
<dd>specifies what should happen if the gaplimit condition is met. A value of 1 (default) means halt probing, while a value of 2 means send last-ditch probes.</dd> 
<dt><code>-l</code> <var>loops</var></dt> 
<dd>specifies the maximum number of loops permitted until probing stops. By default, a value of one is used. A value of zero disables loop checking.</dd> 
<dt><code>-m</code> <var>maxttl</var></dt> 
<dd>specifies the maximum TTL or HLIM value that will be probed. By default, there is no restriction, apart from the 255 hops that the Internet protocols allow.</dd> 
<dt><code>-M</code></dt> 
<dd>specifies that path MTU discovery (PMTUD) should be attempted for the path when the initial traceroute completes. <code>scamper</code> will not conduct PMTUD unless it is probing a responsive destination, as otherwise there is no way to distinguish all packets being lost from just big packets (larger than MTU) being lost.</dd> 
<dt><code>-N</code> <var>squeries</var></dt> 
<dd>specifies the number of consecutive hops that may have an outstanding probe. By default, only one hop may have an outstanding probe. Increasing the number of outstanding probes will allow traceroutes to complete faster, at the expense of sending unnecessary probes. The number of outstanding probes must be less than the gaplimit.</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>specifies the fragmentation offset to use in probes. By default, no offset is used.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>specifies optional arguments to use. The current choices for this option are: <ul> <li><b>dl:</b> specifies that the datalink socket should be used to timestamp packets, and to receive certain packets.</li> <li><b>dtree-noback:</b> specifies that the traceroute should not do backwards probing when using doubletree.</li> <li><b>ptr:</b> lookup hostnames for intermediate traceroute hops.</li> </ul> </dd> 
<dt><code>-p</code> <var>payload</var></dt> 
<dd>specifies the payload of the probe to use as a base. The payload is specified in hexadecimal. Note that the payload supplied is merely a base; the first 2 bytes may be modified to accomplish ICMP-Paris and UDP-Paris traceroute.</dd> 
<dt><code>-P</code> <var>method</var></dt> 
<dd>specifies the traceroute method to use. <code>scamper</code> currently supports five different probe methods: UDP, ICMP, UDP-Paris, ICMP-Paris, TCP, and TCP-ACK. Note: scamper uses UDP-Paris by default, and these options are case insensitive.</dd> 
<dt><code>-q</code> <var>attempts</var></dt> 
<dd>specifies the maximum number of attempts to obtain a response per hop. By default, a value of two is used.</dd> 
<dt><code>-Q</code></dt> 
<dd>specifies that all allocated probes are sent, regardless of how many responses have been received.</dd> 
<dt><code>-r</code> <var>rtraddr</var></dt> 
<dd>specifies the IP address of the router to use.</dd> 
<dt><code>-s</code> <var>sport</var></dt> 
<dd>specifies the source port value to use. For ICMP-based methods, this option specifies the ICMP identifier to use.</dd> 
<dt><code>-S</code> <var>srcaddr</var></dt> 
<dd>specifies the source address to use in probes. The address cannot be spoofed.</dd> 
<dt><code>-t</code> <var>tos</var></dt> 
<dd>specifies the value to set in the IP ToS/DSCP + ECN byte. By default, this byte is set to zero.</dd> 
<dt><code>-T</code></dt> 
<dd>specifies that time exceeded messages from the destination do not cause the trace to be defined as reaching the destination.</dd> 
<dt><code>-U</code> <var>userid</var></dt> 
<dd>specifies an unsigned integer to include with the data collected; the meaning of the user-id is entirely up to the user and has no effect on the behaviour of traceroute.</dd> 
<dt><code>-w</code> <var>wait</var></dt> 
<dd>specifies how long to wait, in seconds, for a reply. By default, a value of 5 is used.</dd> 
<dt><code>-W</code> <var>wait-probe</var></dt> 
<dd>specifies the minimum time to wait, in 10s of milliseconds, between sending consecutive probes. By default the next probe is sent as soon as possible.</dd> 
<dt><code>-z</code> <var>gss-entry</var></dt> 
<dd>specifies an IP address to halt probing when encountered; used with the double-tree algorithm.</dd> 
<dt><code>-Z</code> <var>lss-name</var></dt> 
<dd>specifies the name of the local stop set to use when determining when to halt probing backwards; used with the double-tree algorithm.</dd>
</dl> <h2>PING OPTIONS</h2>
<p>The ping command is used for conducting simple delay measurements with various probe types. The following variations of the <a href="/docs/linux/man/8-ping/">ping</a>(8) options are available:</p>
<p>ping [<code>-R</code>] [<code>-A</code> <var>TCP-ack</var>] [<code>-B</code> <var>payload</var>] [<code>-c</code> <var>probecount</var>] [<code>-C</code> <var>ICMP-sum</var>] [<code>-d</code> <var>dport</var>] [<code>-F</code> <var>sport</var>] [<code>-i</code> <var>wait</var>] [<code>-m</code> <var>ttl</var>] [<code>-M</code> <var>MTU</var>] [<code>-o</code> <var>replycount</var>] [<code>-O</code> <var>options</var>] [<code>-p</code> <var>pattern</var>] [<code>-P</code> <var>method</var>] [<code>-r</code> <var>rtraddr</var>] [<code>-s</code> <var>size</var>] [<code>-S</code> <var>srcaddr</var>] [<code>-T</code> <var>timestamp</var>] [<code>-U</code> <var>userid</var>] [<code>-W</code> <var>timeout</var>] [<code>-z</code> <var>tos</var>]</p>
<dl> 
<dt><code>-A</code> <var>TCP-ack</var></dt> 
<dd>specifies the number to use in the acknowledgement field of the TCP header, or the sequence number field of the TCP header when sending reset probes.</dd> 
<dt><code>-B</code> <var>payload</var></dt> 
<dd>specifies, in a hexadecimal string, the payload to include in each probe.</dd> 
<dt><code>-c</code> <var>probecount</var></dt> 
<dd>specifies the number of probes to send before exiting. By default, a value of 4 is used.</dd> 
<dt><code>-C</code> <var>ICMP-sum</var></dt> 
<dd>specifies the ICMP checksum to use when sending a probe. The payload of each probe will be manipulated so that the checksum is valid.</dd> 
<dt><code>-d</code> <var>dport</var></dt> 
<dd>specifies the destination port to use in each TCP/UDP probe, and the first ICMP sequence number to use in ICMP probes.</dd> 
<dt><code>-F</code> <var>sport</var></dt> 
<dd>specifies the source port to use in each TCP/UDP probe, and the ICMP ID to use in ICMP probes.</dd> 
<dt><code>-i</code> <var>wait</var></dt> 
<dd>specifies the length of time to wait, in seconds, between probes. By default, a value of 1 is used.</dd> 
<dt><code>-m</code> <var>ttl</var></dt> 
<dd>specifies the TTL value to use for outgoing packets. By default, a value of 64 is used.</dd> 
<dt><code>-M</code> <var>MTU</var></dt> 
<dd>specifies a pseudo MTU value. If the response packet is larger than the pseudo MTU, an ICMP packet too big (PTB) message is sent.</dd> 
<dt><code>-o</code> <var>replycount</var></dt> 
<dd>specifies the number of replies required at which time probing may cease. By default, all probes are sent.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>The current choices for this option are: <ul> <li><b>dl:</b> specifies that the ping should use datalink sockets, rather than raw sockets.</li> <li><b>nosrc:</b> specifies that the real address of the host should not be embedded in the payload of the packet when the spoof option is used.</li> <li><b>spoof:</b> specifies that the source address is to be spoofed according to the address specified with the <code>-S</code> option. The address scamper would otherwise use as the source address is embedded in the payload of the probe unless the nosrc option is used.</li> <li><b>tbt:</b> specifies that the goal of the ping is to obtain fragmented responses, so that the <code>-c</code> option specifies how many packets to send, and the <code>-o</code> option specifies how many fragmented responses are desired.</li> </ul> </dd> 
<dt><code>-p</code> <var>pattern</var></dt> 
<dd>specifies the pattern, in hex, to use in probes. Up to 16 bytes may be specified. By default, each probe's bytes are zeroed.</dd> 
<dt><code>-P</code> <var>method</var></dt> 
<dd>specifies the type of ping packets to send. By default, ICMP echo requests are sent. Choices are: ICMP-echo, ICMP-time, TCP-syn, TCP-ack, TCP-ack-sport, TCP-synack, TCP-rst, UDP, and UDP-dport, and these options are case insensitive.</dd> 
<dt><code>-r</code> <var>rtraddr</var></dt> 
<dd>specifies the IP address of the router to use.</dd> 
<dt><code>-R</code></dt> 
<dd>specifies that the record route IP option should be used.</dd> 
<dt><code>-s</code> <var>size</var></dt> 
<dd>specifies the size of the probes to send. The probe size includes the length of the IP and ICMP headers. By default, a probe size of 84 bytes is used for IPv4 pings, and 56 bytes for IPv6 pings.</dd> 
<dt><code>-S</code> <var>srcaddr</var></dt> 
<dd>specifies the source address to use in probes. The address can be spoofed if -O spoof is included.</dd> 
<dt><code>-T</code> <var>timestamp</var></dt> 
<dd>specifies that an IP timestamp option be included. The timestamp option can either be: tsprespec where IP addresses of devices of interest can be specified; tsonly, where timestamps are embedded by devices but no IP addresses are included; and tsandaddr, where timestamps and IP addresses are included by devices in the path. See the examples section for more information.</dd> 
<dt><code>-U</code> <var>userid</var></dt> 
<dd>specifies an unsigned integer to include with the data collected; the meaning of the user-id is entirely up to the user and has no effect on the behaviour of ping.</dd> 
<dt><code>-W</code> <var>timeout</var></dt> 
<dd>specifies how long to wait for responses after the last ping is sent. By default this is one second.</dd> 
<dt><code>-z</code> <var>tos</var></dt> 
<dd>specifies the value to use in the IPv4 ToS/DSCP + ECN byte. By default, this byte is set to zero.</dd>
</dl> <h2>DEALIAS OPTIONS</h2>
<p>The dealias command is used to send probes for the purpose of alias resolution. It supports the mercator technique, where aliases are inferred if a router uses a different address when sending an ICMP response; the ally technique, where aliases are inferred if a sequence of probes sent to alternating IP addresses yields responses with incrementing, interleaved IP-ID values; radargun, where probes are sent to a set of IP addresses in multiple rounds and aliases are inferred by post-processing the results; prefixscan, where an alias is searched in a prefix for a specified IP address; and bump, where two addresses believed to be aliases are probed in an effort to force their IP-ID values out of sequence. The following options are available for the <code>scamper</code> dealias command:</p>
<p>dealias [<code>-d</code> <var>dport</var>] [<code>-f</code> <var>fudge</var>] [<code>-m</code> <var>method</var>] [<code>-o</code> <var>replyc</var>] [<code>-O</code> <var>option</var>] [<code>-p</code> <var>probe-options</var>] [<code>-q</code> <var>attempts</var>] [<code>-r</code> <var>wait-round</var>] [<code>-s</code> <var>sport</var>] [<code>-t</code> <var>ttl</var>] [<code>-U</code> <var>userid</var>] [<code>-w</code> <var>wait-timeout</var>] [<code>-W</code> <var>wait-probe</var>] [<code>-x</code> <var>exclude</var>]</p>
<dl> 
<dt><code>-d</code> <var>dport</var></dt> 
<dd>specifies the destination port to use when sending probes. Only valid for the mercator technique; destination ports can be specified in probedefs defined with <code>-p</code> for other alias resolution methods.</dd> 
<dt><code>-f</code> <var>fudge</var></dt> 
<dd>specifies a fudge factor for alias matching. Defaults to 200. Only valid for ally and bump.</dd> 
<dt><code>-m</code> <var>method</var></dt> 
<dd>specifies which method to use for alias resolution. Valid options are: ally, bump, mercator, prefixscan, and radargun, and these options are case insensitive.</dd> 
<dt><code>-o</code> <var>replyc</var></dt> 
<dd>specifies how many replies to wait for. Only valid for prefixscan.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>allows alias resolution behaviour to be further tailored. The current choices for this option are: <ul> <li><b>inseq:</b> where IP-ID values are required to be strictly in sequence (with no tolerance for packet reordering)</li> <li><b>shuffle:</b> randomise the order of probes sent each round; only valid for radargun probing.</li> <li><b>nobs:</b> do not allow for byte swapped IP-ID values in responses. Valid for ally and prefixscan.</li> </ul> </dd> 
<dt><code>-p</code> <var>probedef</var></dt> 
<dd>specifies a definition for a probe. Possible options are: <dl> 
<dt><code>-c</code> <var>sum</var></dt> 
<dd>specifies what ICMP checksum to use for ICMP probes. The payload of the probe will be altered appropriately.</dd> 
<dt><code>-d</code> <var>dst-port</var></dt> 
<dd>specifies the destination port of the probe. Defaults to 33435.</dd> 
<dt><code>-F</code> <var>src-port</var></dt> 
<dd>specifies the source port of the probe. Defaults to (pid &amp; 0x7fff) + 0x8000.</dd> 
<dt><code>-i</code> <var>IP</var></dt> 
<dd>specifies the destination IP address of the probe.</dd> 
<dt><code>-M</code> <var>mtu</var></dt> 
<dd>specifies the pseudo MTU to use when soliciting fragmented responses.</dd> 
<dt><code>-P</code> <var>method</var></dt> 
<dd>specifies which method to use for the probe. Valid options are: UDP, UDP-dport, TCP-ack, TCP-ack-sport, TCP-syn-sport, and ICMP-echo, and these options are case insensitive.</dd> 
<dt><code>-s</code> <var>size</var></dt> 
<dd>specifies the size of the probes to send.</dd> 
<dt><code>-t</code> <var>ttl</var></dt> 
<dd>specifies the IP time to live of the probe.</dd> </dl> The ally method accepts up to two probe definitions; the prefixscan method expects one probe definition; radargun expects at least one probe definition; bump expects two probe definitions.</dd> 
<dt><code>-q</code> <var>attempts</var></dt> 
<dd>specifies how many times a probe should be retried if it does not obtain a useful response.</dd> 
<dt><code>-r</code> <var>wait-round</var></dt> 
<dd>specifies how many milliseconds to wait between probing rounds with radargun.</dd> 
<dt><code>-s</code> <var>sport</var></dt> 
<dd>specifies the source port to use when sending probes. Only valid for mercator.</dd> 
<dt><code>-t</code> <var>ttl</var></dt> 
<dd>specifies the time-to-live of probes sent. Only valid for mercator.</dd> 
<dt><code>-U</code> <var>userid</var></dt> 
<dd>specifies an unsigned integer to include with the data collected; the meaning of the user-id is entirely up to the user and has no effect on the behaviour of dealias.</dd> 
<dt><code>-w</code> <var>wait-timeout</var></dt> 
<dd>specifies how long to wait in seconds for a reply from the remote host.</dd> 
<dt><code>-W</code> <var>wait-probe</var></dt> 
<dd>specifies how long to wait in milliseconds between probes.</dd> 
<dt><code>-x</code> <var>exclude</var></dt> 
<dd>specifies an IP address to exclude when using the prefixscan method. May be specified multiple times to exclude multiple addresses.</dd>
</dl> <h2>HOST OPTIONS</h2>
<p>The host command can issue requests to a domain name server. The following options are available for the <code>scamper</code> host command:</p>
<p>host [<code>-r</code>] [<code>-R</code> <var>retry-count</var>] [<code>-s</code> <var>server-ip</var>] [<code>-t</code> <var>type</var>] [<code>-U</code> <var>userid</var>] [<code>-W</code> <var>wait</var>]</p>
<dl> 
<dt><code>-r</code></dt> 
<dd>specifies that this query is a non-recursive query. The default is to issue a recursive query.</dd> 
<dt><code>-R</code> <var>retry-count</var></dt> 
<dd>specifies the number of retries. The default is to send one retry.</dd> 
<dt><code>-s</code> <var>server-ip</var></dt> 
<dd>specifies the IP address of the name server to query instead of the default nameserver.</dd> 
<dt><code>-t</code> <var>type</var></dt> 
<dd>specifies the DNS query type. The type argument can be one of the following: A, AAAA, PTR, and MX. The default is A if a name is queried, or a PTR if an IP address is queried.</dd> 
<dt><code>-U</code> <var>userid</var></dt> 
<dd>specifies an unsigned integer to include with the data collected; the meaning of the user-id is entirely up to the user and has no effect on the behaviour of host.</dd> 
<dt><code>-W</code> <var>wait</var></dt> 
<dd>specifies the number of seconds to wait for a response. The default is to wait for five seconds.</dd>
</dl> <h2>NEIGHBOUR DISCOVERY OPTIONS</h2>
<p>The neighbourdisc command attempts to find the layer-2 address of a given IP address using IPv4 ARP or IPv6 Neighbour Discovery. The following options are available for the <code>scamper</code> neighbourdisc command:</p>
<p>neighbourdisc [<code>-FQ</code>] [<code>-i</code> <var>interface</var>] [<code>-o</code> <var>reply-count</var>] [<code>-q</code> <var>attempts</var>] [<code>-w</code> <var>wait</var>]</p>
<dl> 
<dt><code>-F</code></dt> 
<dd>specifies that we only want the first response.</dd> 
<dt><code>-Q</code></dt> 
<dd>specifies that we want to send all attempts.</dd> 
<dt><code>-i</code> <var>interface</var></dt> 
<dd>specifies the name of the interface to use for neighbour discovery.</dd> 
<dt><code>-o</code> <var>reply-count</var></dt> 
<dd>specifies how many replies we wait for.</dd> 
<dt><code>-q</code> <var>attempts</var></dt> 
<dd>specifies how many probes we send out.</dd> 
<dt><code>-w</code> <var>wait</var></dt> 
<dd>specifies how long to wait between probes in milliseconds. Defaults to 1000.</dd>
</dl> <h2>TBIT OPTIONS</h2>
<p>The tbit command can be used to infer TCP behaviour of a specified host. At present, it implements tests to check the ability of the host to respond to ICMP Packet Too Big messages, respond to Explicit Congestion Notification, test Selective Acknowledgement behaviour, the Initial Congestion Window, and resilience to Blind Attacks. The following options are available for the <code>scamper</code> tbit command:</p>
<p>tbit [<code>-t</code> <var>type</var>] [<code>-p</code> <var>app</var>] [<code>-d</code> <var>dport</var>] [<code>-s</code> <var>sport</var>] [<code>-a</code> <var>acks</var>] [<code>-b</code> <var>ASN</var>] [<code>-i</code> <var>ICW</var>] [<code>-f</code> <var>cookie</var>] [<code>-L</code> <var>limit</var>] [<code>-m</code> <var>mss</var>] [<code>-M</code> <var>mtu</var>] [<code>-o</code> <var>offset</var>] [<code>-O</code> <var>option</var>] [<code>-P</code> <var>ptbsrc</var>] [<code>-q</code> <var>attempts</var>] [<code>-S</code> <var>srcaddr</var>] [<code>-T</code> <var>ttl</var>] [<code>-u</code> <var>url</var>] [<code>-U</code> <var>userid</var>] [<code>-w</code> <var>wscale</var>]</p>
<dl> 
<dt><code>-t</code> <var>type</var></dt> 
<dd>specifies which type of testing to use. Valid options are: pmtud, ecn, null, sack-rcvr, icw, abc, blind-rst, blind-syn, blind-data.</dd> 
<dt><code>-p</code> <var>app</var></dt> 
<dd>specifies what kind of traffic to generate for testing. Destination port defaults the application standard port. Valid applications are: http, bgp.</dd> 
<dt><code>-d</code> <var>dport</var></dt> 
<dd>specifies the destination port for the packets being sent. Defaults are application-specific.</dd> 
<dt><code>-s</code> <var>sport</var></dt> 
<dd>specifies the source port for the packets being sent. Default is based of the <code>scamper</code> process id.</dd> 
<dt><code>-a</code> <var>acks</var></dt> 
<dd>specifies the sequence of packets that should be acknowledged as part of the ABC test.</dd> 
<dt><code>-b</code> <var>ASN</var></dt> 
<dd>specifies the autonomous system number (ASN) that should be used when establishing a BGP session.</dd> 
<dt><code>-i</code> <var>ICW</var></dt> 
<dd>specifies the initial congestion window (ICW) that we expect from the peer when conducting the ABC test.</dd> 
<dt><code>-f</code> <var>cookie</var></dt> 
<dd>specifies the TCP fast open cookie that should be used when establishing a TCP connection.</dd> 
<dt><code>-L</code> <var>limit</var></dt> 
<dd>test the response to a theoretical limit (L) value with ABC.</dd> 
<dt><code>-m</code> <var>mss</var></dt> 
<dd>specifies the maximum segment size to advertise to the remote host.</dd> 
<dt><code>-M</code> <var>mtu</var></dt> 
<dd>specifies the MTU to use in a Packet Too Big message.</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>specifies the sequence number offset to use when conducting blind-syn and blind-rst tests, and the acknowledgement number offset to use when conducting a blind-data test.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>allows tbit behaviour to be further tailored. The current choices for this option are: <ul> <li><b>blackhole:</b> for PMTUD testing, do not send Packet Too Big messages; this tests to ability of a host to infer a PMTUD blackhole and work around it.</li> <li><b>tcpts:</b> advertise support for TCP timestamps when establishing a TCP connection. If the peer supports TCP timestamps, embed timestamps in data packets.</li> <li><b>ipts-syn:</b> use the timestamp IP option in a SYN packet when attempting to establish a TCP connection.</li> <li><b>iprr-syn:</b> use the record-route IP option in a SYN packet when attempting to establish a TCP connection.</li> <li><b>ipqs-syn:</b> use the quick-start IP option in a SYN packet when attempting to establish a TCP connection.</li> <li><b>sack:</b> advertise support for TCP selective acknowledgements (SACK) when establishing a TCP connection.</li> <li><b>fo:</b> advertise support for TCP fast open using the official IANA number assigned for fast open.</li> <li><b>fo-exp:</b> advertise support for TCP fast open using the testing number assigned by IANA for fast open.</li> </ul> </dd> 
<dt><code>-P</code> <var>ptbsrc</var></dt> 
<dd>specifies the source address that should be used to send Packet Too Big messages in the pmtud test.</dd> 
<dt><code>-q</code> <var>attempts</var></dt> 
<dd>specifies the number of attempts to make with each packet to reduce false inferences caused by packet loss.</dd> 
<dt><code>-S</code> <var>srcaddr</var></dt> 
<dd>specifies the source address that should be used in TCP packets sent by the tbit test.</dd> 
<dt><code>-T</code> <var>ttl</var></dt> 
<dd>specifies the IP time-to-live value that should be used in TCP packets sent by the tbit test.</dd> 
<dt><code>-u</code> <var>url</var></dt> 
<dd>specifies a url to use when using the http application method. If the url starts with https, the tbit test begins with a TLS handshake.</dd> 
<dt><code>-U</code> <var>userid</var></dt> 
<dd>specifies an unsigned integer to include with the data collected; the meaning of the user-id is entirely up to the user and has no effect on the behaviour of tbit.</dd> 
<dt><code>-w</code> <var>wscale</var></dt> 
<dd>specifies the window scale option to use when establishing the TCP connection.</dd>
</dl> <h2>TRACELB OPTIONS</h2>
<p>The tracelb command is used to infer all per-flow load-balanced paths between a source and destination using the multipath discovery algorithm (MDA). The following options are available for the <code>scamper</code> tracelb command:</p>
<p>tracelb [<code>-c</code> <var>confidence</var>] [<code>-d</code> <var>dport</var>] [<code>-f</code> <var>firsthop</var>] [<code>-g</code> <var>gaplimit</var>] [<code>-O</code> <var>option</var>] [<code>-P</code> <var>method</var>] [<code>-q</code> <var>attempts</var>] [<code>-r</code> <var>rtraddr</var>] [<code>-Q</code> <var>maxprobec</var>] [<code>-s</code> <var>sport</var>] [<code>-t</code> <var>tos</var>] [<code>-U</code> <var>userid</var>] [<code>-w</code> <var>wait-timeout</var>] [<code>-W</code> <var>wait-probe</var>]</p>
<dl> 
<dt><code>-c</code> <var>confidence</var></dt> 
<dd>specifies the level of confidence we want to attain that there are no more parallel load balanced paths at a given hop. Valid values are 95 (default) and 99, for 95% confidence and 99% confidence respectively.</dd> 
<dt><code>-d</code> <var>dport</var></dt> 
<dd>specifies the base destination port to use. Defaults to 33435, the default used by <a href="/docs/linux/man/8-traceroute/">traceroute</a>(8).</dd> 
<dt><code>-f</code> <var>firsthop</var></dt> 
<dd>specifies how many hops away we should start probing.</dd> 
<dt><code>-g</code> <var>gaplimit</var></dt> 
<dd>specifies how many consecutive unresponsive hops are permitted before probing down a branch halts. Defaults to three.</dd> 
<dt><code>-O</code> <var>option</var></dt> 
<dd>allows tracelb behaviour to be further tailored. The current choices for this option are: <ul> <li><b>ptr:</b> do Domain Name System pointer (PTR) record lookups for IP addresses.</li> </ul> </dd> 
<dt><code>-P</code> <var>method</var></dt> 
<dd>specifies which method we should use to do the probing. Valid options are: UDP-dport, ICMP-echo, UDP-sport, TCP-sport, and TCP-ack-sport. Note: scamper uses UDP-dport by default, and these options are case insensitive.</dd> 
<dt><code>-q</code> <var>attempts</var></dt> 
<dd>specifies how many probes we should send in an attempt to receive a reply. Defaults to 2.</dd> 
<dt><code>-Q</code> <var>maxprobec</var></dt> 
<dd>specifies the maximum number of probes we ever want to send. Defaults to 3000.</dd> 
<dt><code>-r</code> <var>rtraddr</var></dt> 
<dd>specifies the IP address of the router to use.</dd> 
<dt><code>-s</code> <var>sport</var></dt> 
<dd>specifies to the source port to use when sending probes. Default based on process ID.</dd> 
<dt><code>-t</code> <var>tos</var></dt> 
<dd>specifies the value for the IP Type-of-service field for outgoing probes. Defaults to 0.</dd> 
<dt><code>-U</code> <var>userid</var></dt> 
<dd>specifies an unsigned integer to include with the data collected; the meaning of the user-id is entirely up to the user and has no effect on the behaviour of tracelb.</dd> 
<dt><code>-w</code> <var>wait-timeout</var></dt> 
<dd>specifies in seconds how long to wait for a reply to a probe. Defaults to 5.</dd> 
<dt><code>-W</code> <var>wait-probe</var></dt> 
<dd>specifies in 1/100ths of seconds how long to wait between probes. Defaults to 25 (i.e. 250ms).</dd>
</dl> <h2>STING OPTIONS</h2>
<p>The sting command is used to infer one-way loss using an algorithm with TCP probes. It requires the firewall be enabled in scamper using the <code>-F</code> option. The following options are available for the <code>scamper</code> sting command:</p>
<p>sting [<code>-c</code> <var>count</var>] [<code>-d</code> <var>dport</var>] [<code>-f</code> <var>distribution</var>] [<code>-h</code> <var>request</var>] [<code>-H</code> <var>hole</var>] [<code>-i</code> <var>inter</var>] [<code>-m</code> <var>mean</var>] [<code>-s</code> <var>sport</var>]</p>
<dl> 
<dt><code>-c</code> <var>count</var></dt> 
<dd>specifies the number of samples to make. By default 48 samples are sent, as this value is the current default of the FreeBSD TCP reassembly queue length. Sting 0.7 uses 100 samples.</dd> 
<dt><code>-d</code> <var>dport</var></dt> 
<dd>specifies the base destination port to use. Defaults to 80, the default port used by the HTTP protocol.</dd> 
<dt><code>-f</code> <var>distribution</var></dt> 
<dd>specifies the delay distribution of samples. By default a uniform distribution is constructed. Other distributions are currently not implemented in scamper's implementation of sting.</dd> 
<dt><code>-h</code> <var>request</var></dt> 
<dd>specifies the default request to make. Currently not implemented.</dd> 
<dt><code>-H</code> <var>hole</var></dt> 
<dd>specifies the size of the initial hole left in the request. The default is 3 bytes, the same as sting-0.7.</dd> 
<dt><code>-i</code> <var>inter</var></dt> 
<dd>specifies the inter-phase delay between data seeding and hole filling, in milliseconds. By default, sting waits 2000ms between phases.</dd> 
<dt><code>-m</code> <var>mean</var></dt> 
<dd>specifies the mean rate to send packets in the data phase, in milliseconds. By default, sting waits 100ms between probes.</dd> 
<dt><code>-s</code> <var>sport</var></dt> 
<dd>specifies to the source port to use when sending probes. Default is based on the process ID.</dd>
</dl> <h2>SNIFF OPTIONS</h2>
<p>The sniff command is used to capture packets matching a specific signature. At present, the only supported signature is ICMP echo packets with a specific ID value, or packets containing such a quote. The following options are available for the <code>scamper</code> sniff command:</p>
<p>sting [<code>-c</code> <var>limit-pktc</var>] [<code>-G</code> <var>limit-time</var>] [<code>-S</code> <var>ipaddr</var>] [<code>-U</code> <var>userid</var>] &lt;expression&gt;</p>
<dl> 
<dt><code>-c</code> <var>limit-pktc</var></dt> 
<dd>specifies the maximum number of packets to capture.</dd> 
<dt><code>-G</code> <var>limit-time</var></dt> 
<dd>specifies the maximum time, in seconds, to capture packets.</dd> 
<dt><code>-S</code> <var>ipaddr</var></dt> 
<dd>specifies the IP address that packets must arrive using. scamper uses the IP address to identify the appropriate interface to listen for packets.</dd> 
<dt><code>-U</code> <var>userid</var></dt> 
<dd>specifies an unsigned integer to include with the data collected; the meaning of the user-id is entirely up to the user and has no effect on the behaviour of sniff.</dd>
</dl>
<p>The sole supported expression is icmp[icmpid] == X, where X is the ICMP-ID to select.</p> <h2>DATA COLLECTION FEATURES</h2>
<p><code>scamper</code> has two data output formats. The first is a human-readable format suitable for one-off data collection and measurement. The second, known as <code>warts</code>, is a binary format that records much more meta-data and is more precise than the human-readable format.</p>
<p><code>scamper</code> is designed for Internet-scale measurement, where large lists of targets are supplied for probing. <code>scamper</code> has the ability to probe multiple lists simultaneously, with each having a mix rate that specifies the priority of the list. <code>scamper</code> can also make multiple cycles over a list of addresses.</p>
<p>When writing output to a <code>warts</code> file, <code>scamper</code> records details of the list and cycle that each measurement task belongs to.</p> <h2>CONTROL SOCKET</h2>
<p>When started with the <code>-P</code> option, <code>scamper</code> allows inter-process communication via a TCP socket bound to the supplied port on the local host. This socket is useful for controlling the operation of a long-lived <code>scamper</code> process. A client may interact with scamper by using <a href="/docs/linux/man/1-telnet/">telnet</a>(1) to open a connection to the supplied port.</p>
<p>The following control socket commands are available.</p>
<dl> 
<dt><code>exit</code></dt> 
<dd>The exit command closes the current control socket connection.</dd> 
<dt><code>attach</code> <var>argument ...</var></dt> 
<dd>The attach command changes how <code>scamper</code> accepts and replies to commands, returning results straight over the control socket. See <b>ATTACH</b> section below for details on which commands <code>scamper</code> accepts. <dl> 
<dt><code>format</code> <var>string</var></dt> 
<dd>The data format requested. The two options are warts, and json. The warts binary data is uuencoded. The json is plain json text. By default, <code>scamper</code> uses warts.</dd> 
<dt><code>priority</code> <var>uint32_t</var></dt> 
<dd>The mixing priority of this source, relative to other scamper sources. By default, <code>scamper</code> uses a priority of '1' -- all sources are mixed equally.</dd> </dl> </dd> 
<dt><code>get</code> <var>argument</var></dt> 
<dd>The get command returns the current setting for the supplied argument. Valid argument values are: holdtime, monitorname, nameserver, pid, pps, sport, version.</dd> 
<dt><code>set</code> <var>argument ...</var></dt> 
<dd>The set command sets the current setting for the supplied argument. Valid argument values are: holdtime, monitorname, nameserver, pps.</dd> 
<dt><code>source</code> <var>argument ...</var></dt> 
<dd> <dl> 
<dt><code>add</code> <var>arguments</var></dt> 
<dd>The <code>source add</code> command allows a new input source to be added. It accepts the following arguments: <dl> 
<dt><code>name</code> <var>string</var></dt> 
<dd>The name of the source. This parameter is mandatory.</dd> 
<dt><code>descr</code> <var>string</var></dt> 
<dd>An optional string describing the source.</dd> 
<dt><code>command</code> <var>string</var></dt> 
<dd>The command to execute for each address supplied. If not supplied, the default command is used.</dd> 
<dt><code>list_id</code> <var>uint32_t</var></dt> 
<dd>An optional numeric list identifier, assigned by a human. If not supplied, a value of zero is used.</dd> 
<dt><code>cycle_id</code> <var>uint32_t</var></dt> 
<dd>An optional numeric initial cycle identifier to use, assigned by a human. If not supplied, a value of one is used.</dd> 
<dt><code>priority</code> <var>uint32_t</var></dt> 
<dd>An optional numeric value that specifies the mix rate of measurements from the source compared to other sources. If not supplied, a mix rate of one is used. A value of zero causes the source to be created, but not actively used.</dd> 
<dt><code>outfile</code> <var>string</var></dt> 
<dd>The name of the output file to write results to, previously defined with <code>outfile open</code>. If not supplied, the default output file is used.</dd> 
<dt><code>file</code> <var>string</var></dt> 
<dd>The name of the input file to read target addresses from. This parameter is mandatory if the source is a managed source.</dd> 
<dt><code>cycles</code> <var>integer</var></dt> 
<dd>The number of cycles to make over the target address file. If zero, <code>scamper</code> will loop indefinitely over the file. This parameter is ignored unless a managed source is defined.</dd> 
<dt><code>autoreload</code> [<code>on</code> | <code>off</code>]</dt> 
<dd>This parameter specifies if the target address file should be re-read whenever a cycle is completed, or if the same set of target addresses as the previous cycle should be used. If not specified, the file is not automatically reloaded at cycle time.</dd> </dl> </dd> 
<dt><code>update</code> <var>name arguments</var></dt> 
<dd>The <code>source update</code> command allows some properties of an existing source to be modified. The source to update is specified with the <var>name</var> parameter. Valid parameters are: autoreload, cycles, and priority.</dd> 
<dt><code>list</code> <var>...</var></dt> 
<dd>The <code>source list</code> command provides a listing of all currently defined sources. The optional third <var>name</var> parameter restricts the listing to the source specified.</dd> 
<dt><code>cycle</code> <var>name</var></dt> 
<dd>The <code>source cycle</code> command manually inserts a cycle marker in an adhoc source.</dd> 
<dt><code>delete</code> <var>name</var></dt> 
<dd>The <code>source delete</code> command deletes the named source, if possible.</dd> </dl> </dd> 
<dt><code>outfile</code> <var>argument ...</var></dt> 
<dd>The outfile commands provide the ability to manage output files. It accepts the following arguments: <dl> 
<dt><code>open</code> <var>...</var></dt> 
<dd>The <code>outfile open</code> command allows a new output file to be defined. It accepts the following parameters: <dl> 
<dt><code>name</code> <var>alias</var></dt> 
<dd>The alias of the output file. This parameter is mandatory.</dd> 
<dt><code>file</code> <var>string</var></dt> 
<dd>The filename of the output file. This parameter is mandatory.</dd> 
<dt><code>mode</code> [<code>truncate</code> | <code>append</code>]</dt> 
<dd>How the file will be opened. If the append mode is used, any existing file with the specified name will be appended to. If the truncate mode is used, any existing file will be truncated when it is opened.</dd> </dl> </dd> 
<dt><code>close</code> <var>alias</var></dt> 
<dd>The <code>outfile close</code> command allows an existing output file to be closed. The mandatory <var>alias</var> parameter specifies which output file to close. An output file that is currently referenced is not able to be closed. To close a file that is currently referenced, a new outfile must be opened, and then the <code>outfile swap</code> command be used.</dd> 
<dt><code>swap</code> <var>alias1 alias2</var></dt> 
<dd>The <code>outfile swap</code> command swaps the file associated with each output file.</dd> 
<dt><code>list</code></dt> 
<dd>The <code>outfile list</code> command outputs a list of the existing outfiles.</dd> </dl> </dd> 
<dt><code>observe sources</code></dt> 
<dd>This command allows for monitoring of source events. When executed, the control socket will then supply event notices whenever a source is added, updated, deleted, finished, or cycled. Each event is prefixed with a count of the number of seconds elapsed since the Unix epoch. The following examples illustrate the event monitoring capabilities:  <p><code>EVENT 1169065640 source add name 'foo' list_id 5 priority 1</code></p> <p><code>EVENT 1169065641 source update 'foo' priority 15</code></p> <p><code>EVENT 1169065642 source cycle 'bar' id 2</code></p> <p><code>EVENT 1169065650 source finish 'bar'</code></p> <p><code>EVENT 1169065661 source delete 'foo'</code></p> </dd> 
<dt><code>shutdown</code> <var>argument</var></dt> 
<dd>The shutdown argument allows the <code>scamper</code> process to be exited cleanly. The following arguments are supported <dl> 
<dt><code>done</code></dt> 
<dd>The <code>shutdown done</code> command requests that <code>scamper</code> shuts down when the current tasks, as well as all remaining cycles, have completed.</dd> 
<dt><code>flush</code></dt> 
<dd>The <code>shutdown flush</code> command requests that <code>scamper</code> flushes all remaining tasks queued with each list, finishes all current tasks, and then shuts down.</dd> 
<dt><code>now</code></dt> 
<dd>The <code>shutdown now</code> command causes <code>scamper</code> to shutdown immediately. Unfinished tasks are purged.</dd> 
<dt><code>cancel</code></dt> 
<dd>The <code>shutdown cancel</code> command cancels any pending shutdown.</dd> </dl> </dd>
</dl> <h2>ATTACH MODE</h2>
<p>In attach mode, none of the usual interactive mode commands are usable. Instead, commands may be entered directly and results will be sent back directly over the control socket. Commands are specified just as they would be with the -I flag for a command-line invocation of <code>scamper</code>. Replies are split into lines by single \n characters and have one of the following formats:</p>
<dl> 
<dt><code>ERR</code> <var>...</var></dt> 
<dd>A line starting with the 3 characters &quot;ERR&quot; indicates an error has occurred. The rest of the line will contain an error message.</dd> 
<dt><code>OK</code> <var>id-num</var></dt> 
<dd>A line with the 2 characters &quot;OK&quot; indicates that scamper has accepted the command. <code>scamper</code> versions after 20110623 return an id number associated with the command, which allow the task to be halted by subsequently issuing a &quot;halt&quot; instruction.</dd> 
<dt><code>MORE</code></dt> 
<dd>A line with just the 4 characters &quot;MORE&quot; indicates that scamper has the capacity to accept more probing commands to run in parallel.</dd> 
<dt><code>DATA</code> <var>length</var></dt> 
<dd>A line starting with the 4 characters &quot;DATA&quot; follow by a space then a base-10 number indicates the start of result. <var>length</var> specifies the number of characters of the data, including newlines. The data is in binary warts format and uuencoded before transmission.</dd>
</dl>
<p>To exit attached mode the client must send a single line containing &quot;done&quot;. To halt a command that has not yet completed, issue a &quot;halt&quot; instruction with the id number returned when the command was accepted as the sole parameter.</p> <h2>EXAMPLES</h2>
<p>To use the default traceroute command to trace the path to 192.0.2.1:</p>
<p>scamper -i 192.0.2.1</p>
<p>To infer Path MTU changes in the network and associate them with a traceroute path:</p>
<p>scamper -I &quot;trace -P udp-paris -M 192.0.2.1&quot;</p>
<p>To use paris traceroute with ICMP probes, using 3 probes per hop, sending all probes, writing to a specified warts file:</p>
<p>scamper -O warts -o file.warts -I &quot;trace -P icmp-paris -q 3 -Q 192.0.2.1&quot;</p>
<p>To conduct a traceroute and a ping to two different addresses using the default traceroute and ping parameters, writing to a specified warts file:</p>
<p>scamper -O warts -o file.warts -I &quot;trace 192.0.2.1&quot; &quot;ping 192.0.2.2&quot;</p>
<p>To ping a series of addresses defined in <var>filename</var>, probing each address 10 times:</p>
<p>scamper -c &quot;ping -c 10&quot; <var>filename</var></p>
<p>Care must be taken with shell quoting when using commands with multiple levels of quoting, such as when giving a probe description with a dealias command. The following sends UDP probes to alternating IP addresses, one second apart, and requires the IP-ID values returned to be strictly in sequence.</p>
<p>scamper -O warts -o ally.warts -I &quot;dealias -O inseq -W 1000 -m ally -p '-P udp -i 192.0.2.1' -p '-P udp -i 192.0.2.4'&quot;</p>
<p>Alternatively, the following accomplishes the same, but without specifying the UDP probe method twice.</p>
<p>scamper -O warts -o ally.warts -I &quot;dealias -O inseq -W 1000 -m ally -p '-P udp' 192.0.2.1 192.0.2.4&quot;</p>
<p>The following command scans 198.51.100.0/28 for a matching alias to 192.0.2.4, but skips 198.51.100.3.</p>
<p>scamper -O warts -o prefixscan.warts -I &quot;dealias -O inseq -W 1000 -m prefixscan -p '-P udp' -x 198.51.100.3 192.0.2.4 198.51.100.0/28&quot;</p>
<p>The following uses UDP probes to enumerate all per-flow load-balanced paths towards 192.0.2.6 to 99% confidence; it varies the source port with each probe.</p>
<p>scamper -I &quot;tracelb -P udp-sport -c 99 192.0.2.6&quot;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ping/">ping</a>(8), <a href="/docs/linux/man/8-traceroute/">traceroute</a>(8), libscamperfile(3), sc_ally(1), sc_analysis_dump(1), sc_attach(1), sc_ipiddump(1), sc_filterpolicy(1), sc_remoted(1), sc_speedtrap(1), sc_tbitblind(1), sc_tracediff(1), sc_uptime(1), sc_wartscat(1), sc_wartsdump(1), sc_warts2json(1), sc_warts2pcap(1), sc_warts2text(1),</p>
<p><cite>S. Savage, Sting: a TCP-based Network Measurement Tool, 1999 USENIX Symposium on Internet Technologies and Systems.</cite></p>
<p><cite>R. Govindan and H. Tangmunarunkit, Heuristics for Internet Map Discovery, Proc. IEEE INFOCOM 2000.</cite></p>
<p><cite>N. Spring, R. Mahajan, and D. Wetherall, Measuring ISP topologies with Rocketfuel, Proc. ACM SIGCOMM 2002.</cite></p>
<p><cite>A. Medina, M. Allman, and S. Floyd, Measuring the evolution of transport protocols in the Internet, ACM/SIGCOMM Computer Communication Review.</cite></p>
<p><cite>M. Luckie, K. Cho, and B. Owens, Inferring and Debugging Path MTU Discovery Failures, Proc. ACM/SIGCOMM Internet Measurement Conference 2005.</cite></p>
<p><cite>B. Donnet, P. Raoult, T. Friedman, and M. Crovella, Efficient algorithms for large-scale topology discovery, Proc. ACM SIGMETRICS 2005.</cite></p>
<p><cite>B. Augustin, X. Cuvellier, B. Orgogozo, F. Viger, T. Friedman, M. Latapy, C. Magnien, and R. Teixeira, Avoiding traceroute anomalies with Paris traceroute, Proc. ACM/SIGCOMM Internet Measurement Conference 2006.</cite></p>
<p><cite>B. Augustin, T. Friedman, and R. Teixeira, Measuring Load-balanced Paths in the Internet, Proc. ACM/SIGCOMM Internet Measurement Conference 2007.</cite></p>
<p><cite>A. Bender, R. Sherwood, and N. Spring, Fixing Ally's growing pains with velocity modeling, Proc. ACM/SIGCOMM Internet Measurement Conference 2008.</cite></p>
<p><cite>M. Luckie, Scamper: a Scalable and Extensible Packet Prober for Active Measurement of the Internet, Proc. ACM/SIGCOMM Internet Measurement Conference 2010.</cite></p>
<p><cite>R. Beverly, W. Brinkmeyer, M. Luckie, and J.P. Rohrer, IPv6 Alias Resolution via Induced Fragmentation, Proc. Passive and Active Measurement Conference 2013.</cite></p>
<p><cite>M. Luckie, R. Beverly, W. Brinkmeyer, and k claffy, Speedtrap: Internet-scale IPv6 Alias Resolution, Proc. ACM/SIGCOMM Internet Measurement Conference 2013.</cite></p>
<p><cite>M. Luckie, R. Beverly, T. Wu, M. Allman, and k. claffy, Resilience of Deployed TCP to Blind Attacks, Proc. ACM/SIGCOMM Internet Measurement Conference 2015.</cite></p>
<p><cite>J. Czyz, M. Luckie, M. Allman, and M. Bailey, Don't Forget to Lock the Back Door! A Characterization of IPv6 Network Security Policy, Proc. Network and Distributed Systems Security (NDSS) Conference 2016.</cite></p>
<p><cite>M. Luckie, A. Dhamdhere, B. Huffaker, D. Clark, and k. claffy, bdrmap: Inference of Borders Between IP Networks, Proc. ACM/SIGCOMM Internet Measurement Conference 2016.</cite></p>
<p><cite>M. Luckie and R. Beverly, The Impact of Router Outages on the AS-level Internet, Proc. ACM/SIGCOMM Conference 2017.</cite></p> <h2>AUTHORS</h2>
<p><code>scamper</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;. Alistair King contributed an initial implementation of Doubletree; Ben Stasiewicz contributed an initial implementation of TBIT's PMTUD test; Stephen Eichler contributed an initial implementation of TBIT's ECN test; Boris Pfahringer adapted <code>scamper</code> to use GNU autotools, modularised the tests, and updated this man page. Brian Hammond of Internap Network Services Corporation provided an initial implementation of scamper's json output format. Tiange Wu contributed an initial implementation of the blind in-window TBIT test, and Robert Beverly contributed BGP protocol support for TBIT.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><code>scamper</code> development was initially funded by the WIDE project in association with CAIDA. Boris' work was funded by the University of Waikato's Centre for Open Source Innovation.</p>
