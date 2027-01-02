---
title: "softflowd(8)"
name: "softflowd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-softflowd/"
description: "softflowd – Traffic flow monitoring"
---

<p><code>softflowd</code> – Traffic flow monitoring</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>softflowd</code></td> <td>[<code>-6dDhbalN</code>] [<code>-L</code> <var>hoplimit</var>] [<code>-T</code> <var>track_level</var>] [<code>-c</code> <var>ctl_sock</var>] [<code>-i </code> [<var>if_ndx</var>:]<var>interface</var>] [<code>-m</code> <var>max_flows</var>] [<code>-n</code> <var>host:port</var>] [<code>-p</code> <var>pidfile</var>] [<code>-r</code> <var>pcap_file</var>] [<code>-t</code> <var>timeout_name=seconds</var>] [<code>-v</code> <var>netflow_version</var>] [<code>-P</code> <var>transport_protocol</var>] [<code>-A</code> <var>time_format</var>] [<code>-s</code> <var>sampling_rate</var>] [<code>-C</code> <var>capture_length</var>] [<code>-R</code> <var>receive_port</var>] [<code>-S</code> <var>send_interface_name</var>] [<code>-x</code> <var>number_of_mpls_labels</var>] [<code>-e</code> <var>exporter_ip_address</var>] [bpf_expression]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>softflowd</code> is a software implementation of a flow-based network traffic monitor. <code>softflowd</code> reads network traffic and gathers information about active traffic flows. A &quot;traffic flow&quot; is communication between two IP addresses or (if the overlying protocol is TCP or UDP) address/port tuples.</p>
<p>The intended use of <code>softflowd</code> is as a software implementation of Cisco's NetFlow(tm) traffic account system. <code>softflowd</code> supports data export using versions 1, 5, 9 or 10 (a.k.a. IPFIX) of the NetFlow protocol. <code>softflowd</code> can also run in statistics-only mode, where it just collects summary information. However, too few statistics are collected to make this mode really useful for anything other than debugging.</p>
<p>Network traffic may be obtained by listening on a promiscuous network interface (unless the <code>-N</code> option is given) or by reading stored <a href="/docs/linux/man/3-pcap/">pcap</a>(3) files, such as those written by <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8). Traffic may be filtered with an optional <a href="/docs/linux/man/4-bpf/">bpf</a>(4) program, specified on the command-line as <var>bpf_expression</var>. <code>softflowd</code> is IPv6 capable and will track IPv6 flows if the NetFlow export protocol supports it (currently only NetFlow v.9 possesses an IPv6 export capability).</p>
<p><code>softflowd</code> tries to track only active traffic flows. When the flow has been quiescent for a period of time it is expired automatically. Flows may also be expired early if they approach their traffic counts exceed 2 Gib or if the number of flows being tracked exceeds <var>max_flows</var> (default: 8192). In this last case, flows are expired oldest-first.</p>
<p>Upon expiry, the flow information is accumulated into statistics which may be viewed using softflowctl(8). If the <code>-n</code> option has been specified the flow information is formatted in a UDP datagram which is compatible with versions 1, 5 or 9 of Cisco's NetFlow(tm) accounting export format. These records are sent to the specified <var>host</var> and <var>port</var>. The host may represent a unicast host or a multicast group.</p>
<p>The command-line options are as follows:</p>
<dl> 
<dt><code>-n</code> <var>host:port</var></dt> 
<dd>Specify the <var>host</var> and <var>port</var> that the accounting datagrams are to be sent to. The host may be specified using a hostname or using a numeric IPv4 or IPv6 address. Numeric IPv6 addresses should be enclosed in square brackets to avoid ambiguity between the address and the port. The destination port may be a portname listed in <a href="/docs/linux/man/5-services/">services</a>(5) or a numeric port. Comma can be used for specifying multiple destinations.</dd> 
<dt><code>-N</code></dt> 
<dd>Do not put the interface into promiscuous mode. Note that the interface might be in promiscuous mode for some other reason.</dd> 
<dt><code>-i</code> [<var>if_ndx</var>:]<var>interface</var></dt> 
<dd>Specify a network interface on which to listen for traffic. Either the <code>-i</code> or the <code>-r</code> options must be specified.</dd> 
<dt><code>-r</code> <var>pcap_file</var></dt> 
<dd>Specify that <code>softflowd</code> should read from a <a href="/docs/linux/man/3-pcap/">pcap</a>(3) packet capture file (such as one created with the <code>-w</code> option of <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)) file rather than a network interface. <code>softflowd</code> processes the whole capture file and only expires flows when <var>max_flows</var> is exceeded. In this mode, <code>softflowd</code> will not fork and will automatically print summary statistics before exiting.</dd> 
<dt><code>-p</code> <var>pidfile</var></dt> 
<dd>Specify an alternate location to store the process ID when in daemon mode. Default is /var/run/softflowd.pid</dd> 
<dt><code>-c</code> <var>ctlsock</var></dt> 
<dd>Specify an alternate location for the remote control socket in daemon mode. Default is /var/run/softflowd.ctl</dd> 
<dt><code>-m</code> <var>max_flows</var></dt> 
<dd>Specify the maximum number of flows to concurrently track. If this limit is exceeded, the flows which have least recently seen traffic are forcibly expired. In practice, the actual maximum may briefly exceed this limit by a small amount as expiry processing happens less frequently than traffic collection. The default is 8192 flows, which corresponds to slightly less than 800k of working data.</dd> 
<dt><code>-t</code> <var>timeout_name=time</var></dt> 
<dd>Set the timeout names <var>timeout_name</var> to <var>time</var>. Refer to the Timeouts section for the valid timeout names and their meanings. The <var>time</var> parameter may be specified using one of the formats explained in the Time Formats section below.</dd> 
<dt><code>-d</code></dt> 
<dd>Specify that <code>softflowd</code> should not fork and daemonise itself.</dd> 
<dt><code>-6</code></dt> 
<dd>Force <code>softflowd</code> to track IPv6 flows even if the NetFlow export protocol does not support reporting them. This is useful for debugging and statistics gathering only.</dd> 
<dt><code>-D</code></dt> 
<dd>Places <code>softflowd</code> in a debugging mode. This implies the <code>-d</code> and <code>-6</code> flags and turns on additional debugging output.</dd> 
<dt><code>-B</code> <var>size_bytes</var></dt> 
<dd>Libpcap buffer size in bytes</dd> 
<dt><code>-b</code></dt> 
<dd>Bidirectional mode in IPFIX (-b work with -v 10)</dd> 
<dt><code>-a</code></dt> 
<dd>Adjusting time for reading pcap file (-a work with -r)</dd> 
<dt><code>-l</code></dt> 
<dd>Load balancing mode for multiple destinations which are specified with -n</dd> 
<dt><code>-x</code> <var>number_of_mpls_labels</var></dt> 
<dd>specify number of mpls labels for export</dd> 
<dt><code>-h</code></dt> 
<dd>Display command-line usage information.</dd> 
<dt><code>-L</code> <var>hoplimit</var></dt> 
<dd>Set the IPv4 TTL or the IPv6 hop limit to <var>hoplimit</var>. <code>softflowd</code> will use the default system TTL when exporting flows to a unicast host. When exporting to a multicast group, the default TTL will be 1 (i.e. link-local).</dd> 
<dt><code>-T</code> <var>track_level</var></dt> 
<dd>Specify which flow elements <code>softflowd</code> should be used to define a flow. <var>track_level</var> may be one of: “ether” (track everything including source and destination addresses, source and destination port, source and destination ethernet address, vlanid and protocol), “vlan” (track source and destination addresses, source and destination port, vlanid and protocol), “full” (track source and destination addresses, source and destination port and protocol in the flow, the default), “proto” (track source and destination addresses and protocol), or “ip” (only track source and destination addresses). Selecting either of the latter options will produce flows with less information in them (e.g. TCP/UDP ports will not be recorded). This will cause flows to be consolidated, reducing the quantity of output and CPU load that <code>softflowd</code> will place on the system at the cost of some detail being lost.</dd> 
<dt><code>-v</code> <var>netflow_version</var></dt> 
<dd>Specify which version of the NetFlow(tm) protocol <code>softflowd</code> should use for export of the flow data. Supported versions are 1, 5, 9, 10(IPFIX), and psamp. Default is version 5.</dd> 
<dt><code>-P</code> <var>transport_protocol</var></dt> 
<dd>Specify transport layer protocol for exporting packets. Supported transport layer protocols are udp, tcp, and sctp.</dd> 
<dt><code>-A</code> <var>time_format</var></dt> 
<dd>Specify absolute time format form exporting records. Supported time formats are sec, milli, micro, and nano.</dd> 
<dt><code>-s</code> <var>sampling_rate</var></dt> 
<dd>Specify periodical sampling rate (denominator).</dd> 
<dt><code>-C</code> <var>capture_length</var></dt> 
<dd>Specify length for packet capture (snaplen).</dd> 
<dt><code>-R</code> <var>receive_port</var></dt> 
<dd>Specify port number for PSAMP receive mode.</dd> 
<dt><code>-S</code> <var>send_interface_name</var></dt> 
<dd>Specify send interface name. (This option works on Linux only because of use of SO_BINDTODEVICE for setsockopt.)</dd> 
<dt><code>-e</code> <var>exporter_ip_address</var></dt> 
<dd>Specify exporter IPv4 or IPv6 address.</dd>
</dl>
<p>Any further command-line arguments will be concatenated together and applied as a <a href="/docs/linux/man/4-bpf/">bpf</a>(4) packet filter. This filter will cause <code>softflowd</code> to ignore the specified traffic.</p> <h3>Timeouts</h3>
<p><code>softflowd</code> will expire quiescent flows after user-configurable periods. The exact timeout used depends on the nature of the flow. The various timeouts that may be set from the command-line (using the <code>-t</code> option) and their meanings are:</p>
<dl> 
<dt><var>general</var></dt> 
<dd>This is the general timeout applied to all traffic unless overridden by one of the other timeouts.</dd> 
<dt><var>tcp</var></dt> 
<dd>This is the general TCP timeout, applied to open TCP connections.</dd> 
<dt><var>tcp.rst</var></dt> 
<dd>This timeout is applied to a TCP connection when a RST packet has been sent by one or both endpoints.</dd> 
<dt><var>tcp.fin</var></dt> 
<dd>This timeout is applied to a TCP connection when a FIN packet has been sent by both endpoints.</dd> 
<dt><var>udp</var></dt> 
<dd>This is the general UDP timeout, applied to all UDP connections.</dd> 
<dt><var>maxlife</var></dt> 
<dd>This is the maximum lifetime that a flow may exist for. All flows are forcibly expired when they pass <var>maxlife</var> seconds. To disable this feature, specify a <var>maxlife</var> of 0.</dd> 
<dt><var>expint</var></dt> 
<dd>Specify the interval between expiry checks. Increase this to group more flows into a NetFlow packet. To disable this feature, specify a <var>expint</var> of 0.</dd>
</dl>
<p>Flows may also be expired if there are not enough flow entries to hold them or if their traffic exceeds 2 Gib in either direction. softflowctl(8) may be used to print information on the average lifetimes of flows and the reasons for their expiry.</p> <h3>Time Formats</h3>
<p><code>softflowd</code> command-line arguments that specify time may be expressed using a sequence of the form: <var>time</var>[<var>qualifier</var>], where <var>time</var> is a positive integer value and <var>qualifier</var> is one of the following:</p>
 <dl> 
<dt><code>&lt;none&gt;</code></dt> 
<dd>seconds</dd> 
<dt><code>s</code> | <code>S</code></dt> 
<dd>seconds</dd> 
<dt><code>m</code> | <code>M</code></dt> 
<dd>minutes</dd> 
<dt><code>h</code> | <code>H</code></dt> 
<dd>hours</dd> 
<dt><code>d</code> | <code>D</code></dt> 
<dd>days</dd> 
<dt><code>w</code> | <code>W</code></dt> 
<dd>weeks</dd>
</dl> <p>Each member of the sequence is added together to calculate the total time value.</p>
<p>Time format examples:</p>
 <dl> 
<dt>600</dt> 
<dd>600 seconds (10 minutes)</dd> 
<dt>10m</dt> 
<dd>10 minutes</dd> 
<dt>1h30m</dt> 
<dd>1 hour 30 minutes (90 minutes)</dd>
</dl> <h3>Run-time Control</h3>
<p>A daemonised <code>softflowd</code> instance may be controlled using the softflowctl(8) command. This interface allows one to shut down the daemon, force expiry of all tracked flows and extract debugging and summary data. Also, receipt of a <code>SIGTERM</code> or <code>SIGINT</code> will cause <code>softflowd</code> to exit, after expiring all flows (and thus sending flow export packets if <code>-n</code> was specified on the command-line). If you do not want to export flows upon shutdown, clear them first with softflowctl(8) or use softflowctl(8) 's “exit” command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>softflowd -i fxp0</dt> 
<dd>This command-line will cause <code>softflowd</code> to listen on interface fxp0 and to run in statistics gathering mode only (i.e. no NetFlow data export).</dd> 
<dt>softflowd -i fxp0 -n 10.1.0.2:4432</dt> 
<dd>This command-line will cause <code>softflowd</code> to listen on interface fxp0 and to export NetFlow v.5 datagrams on flow expiry to a flow collector running on 10.1.0.2 port 4432.</dd> 
<dt>softflowd -i fxp0 -n 10.1.0.2:4432,10.1.0.3:4432</dt> 
<dd>This command-line will cause <code>softflowd</code> to listen on interface fxp0 and to export NetFlow v.5 datagrams on flow expiry to a flow collector running on 10.1.0.2 port 4432 and 10.1.0.3 port 4432.</dd> 
<dt>softflowd -i fxp0 -l -n 10.1.0.2:4432,10.1.0.3:4432</dt> 
<dd>This command-line will cause <code>softflowd</code> to listen on interface fxp0 and to export NetFlow v.5 datagrams on flow expiry to a flow collector running on 10.1.0.2 port 4432 and 10.1.0.3 port 4432 with load balncing mode. Odd netflow packets will be sent to 10.1.0.2 port 4432 and even netflow packets will be sent to 10.1.0.3 port 4432.</dd> 
<dt>softflowd -v 5 -i fxp0 -n 10.1.0.2:4432 -m 65536 -t udp=1m30s</dt> 
<dd>This command-line increases the number of concurrent flows that <code>softflowd</code> will track to 65536 and increases the timeout for UDP flows to 90 seconds.</dd> 
<dt>softflowd -v 9 -i fxp0 -n 224.0.1.20:4432 -L 64</dt> 
<dd>This command-line will export NetFlow v.9 flows to the multicast group 224.0.1.20. The export datagrams will have their TTL set to 64, so multicast receivers can be many hops away.</dd> 
<dt>softflowd -i fxp0 -p /var/run/sfd.pid.fxp0 -c /var/run/sfd.ctl.fxp0</dt> 
<dd>This command-line specifies alternate locations for the control socket and pid file. Similar command-lines are useful when running multiple instances of <code>softflowd</code> on a single machine.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/var/run/softflowd.pid</dt> 
<dd>This file stores the process ID when <code>softflowd</code> is in daemon mode. This location may be overridden using the <code>-p</code> command-line option.</dd> 
<dt>/var/run/softflowd.ctl</dt> 
<dd>This is the remote control socket. <code>softflowd</code> listens on this socket for commands from softflowctl(8). This location may be overridden using the <code>-c</code> command-line option.</dd>
</dl> <h2>BUGS</h2>
<p>Currently <code>softflowd</code> does not handle maliciously fragmented packets properly, i.e. packets fragemented such that the UDP or TCP header does not fit into the first fragment. It will product correct traffic counts when presented with maliciously fragmented packets, but will not record TCP or UDP port information. Please report bugs in softflowd to https://github.com/irino/softflowd/issues</p> <h2>AUTHORS</h2>
<p>Damien Miller ⟨djm@mindrot.org⟩ <br/> Hitoshi Irino (current maintainer) ⟨irino@sfc.wide.ad.jp⟩</p> <h2>SEE ALSO</h2>
<p>softflowctl(8), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8), <a href="/docs/linux/man/3-pcap/">pcap</a>(3), <a href="/docs/linux/man/4-bpf/">bpf</a>(4)</p> <pre>http://www.ietf.org/rfc/rfc3954.txt
http://www.cisco.com/en/US/products/sw/netmgtsw/ps1964/products_implementation_design_guide09186a00800d6a11.html
http://www.ietf.org/rfc/rfc5101.txt
http://www.ietf.org/rfc/rfc5103.txt
</pre>
