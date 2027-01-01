---
title: "kxdpgun(8)"
name: "kxdpgun"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kxdpgun/"
description: "kxdpgun – XDP-powered DNS benchmarking tool"
---

<p>kxdpgun – XDP-powered DNS benchmarking tool</p> <h2>SYNOPSIS</h2>
<pre><code>kxdpgun [options] -i filename target</code></pre><h2>DESCRIPTION</h2>
<p>Powerful generator of DNS traffic, sending and receiving packets through XDP.</p>
<p>Queries are generated according to a textual file which is read sequentially in a loop until a configured duration elapses. The order of queries is not guaranteed. Responses are received (unless disabled) and counted, but not checked against queries.</p>
<p>The number of parallel threads is autodetected according to the number of queues configured for the network interface.</p> <h3>Parameters</h3> <dl> 
<dt><b><i>filename</i></b></dt> 
<dd>Path to the queries file. See the description below regarding the file format.</dd> 
<dt><b><i>target</i></b></dt> 
<dd>Either the domain name, IPv4 or IPv6 address of a remote target.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-t</b>, <b>--duration</b> <i>seconds</i></dt> 
<dd>Duration of traffic generation, specified as a decimal number in seconds (default is 5.0).</dd> 
<dt><b>-T</b>, <b>--tcp</b>[<b>=</b><i>debug_mode</i>]</dt> 
<dd>Send queries over TCP. See the list of optional debug modes below.</dd> 
<dt><b>-U</b>, <b>--quic</b>[<b>=</b><i>debug_mode</i>]</dt> 
<dd>Send queries over QUIC. See the list of optional debug modes below.</dd> 
<dt><b>-Q</b>, <b>--qps</b> <i>queries</i></dt> 
<dd>Number of queries-per-second (approximately) to be sent (default is 1000). The program is not optimized for low speeds at which it may lose communication packets. The recommended minimum speed is 2 packets per thread (Rx/Tx queue).</dd> 
<dt><b>-b</b>, <b>--batch</b> <i>size</i></dt> 
<dd>Send more queries in a batch. Improves QPS but may affect the counterpart's packet loss (default is 10 for UDP and 1 for TCP/QUIC).</dd> 
<dt><b>-r</b>, <b>--drop</b></dt> 
<dd>Drop incoming responses. Improves QPS, but disables response statistics.</dd> 
<dt><b>-p</b>, <b>--port</b> <i>number</i></dt> 
<dd>Remote destination port (default is 53 for UDP/TCP, 853 for QUIC).</dd> 
<dt><b>-F</b>, <b>--affinity</b> <i>cpu_spec</i></dt> 
<dd>CPU affinity for all threads specified in the format [&lt;cpu_start&gt;][s&lt;cpu_step&gt;], where &lt;cpu_start&gt; is the CPU ID for the first thread and &lt;cpu_step&gt; is the CPU ID increment for next thread (default is 0s1).</dd> 
<dt><b>-i</b>, <b>--infile</b> <i>filename</i></dt> 
<dd>Path to a file with query templates.</dd> 
<dt><b>-B</b>, <b>--binary</b></dt> 
<dd>Specify that input file is in binary format. This format is similar to the TCP DNS message format. The file contains records formatted as 2-octet length (network order) followed by a message in DNS wire format.</dd> 
<dt><b>-I</b>, <b>--interface</b> <i>interface</i></dt> 
<dd>Network interface for outgoing communication. This can be useful in situations when the interfaces are in a bond for example.</dd> 
<dt><b>-l</b>, <b>--local</b> <i>localIP</i>[<b>/</b><i>prefix</i>]</dt> 
<dd>Override the auto-detected source IP address. If an address range is specified instead, various IPs from the range will be used for different queries uniformly (address range not supported in the QUIC mode).</dd> 
<dt><b>-L</b>, <b>--mac-local</b></dt> 
<dd>Override auto-detected local MAC address.</dd> 
<dt><b>-R</b>, <b>--mac-remote</b></dt> 
<dd>Override auto-detected remote MAC address.</dd> 
<dt><b>-v</b>, <b>--vlan</b> <i>id</i></dt> 
<dd>Add VLAN 802.1Q header with the given id. VLAN offloading should be disabled.</dd> 
<dt><b>-e</b>, <b>--edns-size</b> <i>size</i></dt> 
<dd>EDNS UDP payload size, range 512-4096 (default is 1232). Note that over XDP the maximum supported MTU is 1790.</dd> 
<dt><b>-m</b>, <b>--mode</b> <i>mode</i></dt> 
<dd>Set the XDP mode. Supported values are:</dd>
</dl> <ul> <li><b>auto</b> (default) – the XDP mode is selected automatically to achieve the best performance, which means that native driver support is preferred over the generic one, and zero-copy is used if available.</li> <li><b>copy</b> – the XDP socket copy mode is forced even if zero-copy is available. This can resolve various driver issues, but at the cost of lower performance.</li> <li><b>generic</b> – the generic XDP implementation is forced even if native implementation is available. This mode doesn't require support from the driver nor hardware, but offers the worst performance.</li>
</ul>
<dl> 
<dt><b>-G</b>, <b>--qlog</b> <i>path</i></dt> 
<dd>Generate qlog files in the directory specified by <i>path</i>. The directory has to exist. <p>This option is ignored if not in the QUIC mode. The recommended usage is with <b>--quic=R</b> or with low QPS. Otherwise, too many files are generated.</p> </dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Print statistics formatted as json.</dd> 
<dt><b>-S</b>, <b>--stats-period</b> <i>period</i></dt> 
<dd>Report statistics automatically every <i>period</i> milliseconds. <p>These reports contain only metrics collected in the given period.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h3>Queries file format</h3>
<p>Each line describes a query in the form:</p>
<p><i>query_name</i> <i>query_type</i> [<i>flags</i>]</p>
<p>Where <i>query_name</i> is a domain name to be queried, <i>query_type</i> is a record type name, and <i>flags</i> is a single character:</p>
<p><b>E</b> Send query with EDNS.</p>
<p><b>D</b> Request DNSSEC (EDNS + DO flag).</p> <h3>TCP/QUIC debug modes</h3> <dl> 
<dt><b>0</b></dt> 
<dd>Perform full handshake for all connections (QUIC only).</dd> 
<dt><b>1</b></dt> 
<dd>Just send SYN (Initial) and receive SYN-ACK (Handshake).</dd> 
<dt><b>2</b></dt> 
<dd>Perform TCP/QUIC handshake and don't send anything, allow close initiated by counterpart.</dd> 
<dt><b>3</b></dt> 
<dd>Perform TCP/QUIC handshake and don't react further.</dd> 
<dt><b>5</b></dt> 
<dd>Send incomplete query (N-1 bytes) and don't react further.</dd> 
<dt><b>7</b></dt> 
<dd>Send query and don't ACK the response or anything further.</dd> 
<dt><b>8</b></dt> 
<dd>Don't close the connection and ignore close by counterpart.</dd> 
<dt><b>9</b></dt> 
<dd>Operate normally except for not ACKing the final FIN+ACK (TCP only).</dd> 
<dt><b>R</b></dt> 
<dd>Instead of opening a connection for each query, reuse connections.</dd>
</dl><h3>Signals</h3>
<p>Sending USR1 signal to a running process triggers current statistics dump to the standard output. In combination with <b>-S</b> may cause erratic printout timing.</p> <h2>NOTES</h2>
<p>Linux kernel 4.18+ is required.</p>
<p>The utility has to be executed under root or with these capabilities: CAP_NET_RAW, CAP_NET_ADMIN, CAP_SYS_ADMIN, CAP_IPC_LOCK, and CAP_SYS_RESOURCE (Linux &lt; 5.11).</p>
<p>The utility allocates source UDP/TCP ports from the range 2000-65535.</p>
<p>For proper operation of QUIC mode on a multi-queue Mellanox/NVIDIA network card, it may be necessary to set <b>ethtool -X &lt;dev&gt; xfrm none</b>.</p>
<p>Due to the multi-threaded program structure there are slight discrepancies in the timespan during which metrics are collected for any given thread. The statistics printouts ignore this and are thus ever-so-slightly inaccurate. The error margin decreases proportionally to the volume of data &amp; timespan over which they are collected.</p> <h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>EXAMPLES</h2>
<p>Manually created queries file:</p> 
<pre>abc6.example.com. AAAA
nxdomain.example.com. A
notzone. A
a.example.com. NS E
ab.example.com. A D
abcd.example.com. DS D
</pre>
<p>Queries file generated from a zone file (Knot DNS format):</p> 
<pre>cat ZONE_FILE | awk &quot;{print \$1,\$3}&quot; | grep -E &quot;(NS|DS|A|AAAA|PTR|MX|SOA)$&quot; | sort -u -R &gt; queries.txt
</pre>
<p>Basic usage:</p> 
<pre># kxdpgun -i ~/queries.txt 2001:DB8::1
</pre>
<p><i>Using UDP with increased batch size</i>:</p> 
<pre># kxdpgun -t 20 -Q 1000000 -i ~/queries.txt -b 20 -p 8853 192.0.2.1
</pre>
<p><i>Using TCP</i>:</p> 
<pre># kxdpgun -t 20 -Q 100000 -i ~/queries.txt -T -p 8853 192.0.2.1
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kdig/">kdig</a>(1)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
