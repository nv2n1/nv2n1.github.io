---
title: "argus(8)"
name: "argus"
section: "8"
letter: "a"
url: "/docs/linux/man/8-argus/"
description: "argus – audit record generation and utilization system"
---

<p>argus – audit record generation and utilization system</p> <h2>SYNOPSIS</h2>
<pre><code>argus [ options ] [ filter expression ]</code></pre><h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient, LLC All rights reserved.</p> <h2>DESCRIPTION</h2>
<p><b>Argus</b> is a data network transaction auditing tool that categorizes and tracks network packets that match the libpcap filter <i>expression</i> into a protocol-specific network flow transaction model. <b>Argus</b> reports on the transactions that it discovers, as periodic network flow data, that is suitable for historical and near real-time processing for forensics, trending and alarm/alerting.</p>
<p>Designed to run as a daemon, <b>argus</b> reads packets directly from a network interface, classifies the packets into network transacations and appends the resulting network flow data to a log file or open socket connected to an <b>argus</b> client (such as <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b>). <b>Argus</b> can also read packet information from <b>tcpdump(1)</b> , <b>snoop(1)</b> , <b>NLANR's Moat Time Sequence Header</b> or <b>Endaces ERF</b> raw packet files. <b>Argus</b> can also be configured to append its transaction logs to stdout.</p>
<p><b>Argus</b> can provide address based access control for its socket connection facility using <b>tcp_wrappers</b> , and it can provide strong authentication and confidentiality protection using <b>SASL2</b> technology. Refer to package documentation to enable each of these services.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Generate application byte metrics in each audit record.</dd> 
<dt><b>-b</b></dt> 
<dd>Dump the compiled packet-matching code to stdout and stop. This is used to debug filter expressions.</dd> 
<dt><b>-B</b></dt> 
<dd>&lt;addr&gt; Specify the bind interface address for remote access. Acceptable values are IP version 4 addresses. The default is to bind to INADDR_ANY address.</dd> 
<dt><b>-c</b></dt> 
<dd>&lt;dir&gt; Specify a chroot directory to use after privilege access is complete. Must be super user to use this option.</dd> 
<dt><b>-C</b></dt> 
<dd>Run argus in control plane capture mode. This sets the interface packet snap length to capture full packets, and to enable detailed flow tracking for supported control plane protocols.</dd> 
<dt><b>-d</b></dt> 
<dd>Run argus as a daemon. This will cause argus to do the things that Unix daemons do and return, if there were no errors, with argus running as a detached process.</dd> 
<dt><b>-D</b></dt> 
<dd>&lt;level&gt; Print debug messages to stderr. The higher the <b>&lt;level&gt;</b> the more information printed. Acceptable levels are 1-8.</dd> 
<dt><b>-e</b></dt> 
<dd>&lt;value&gt; Specify the source identifier for this <b>argus</b>. Acceptable values are numbers, strings, hostnames or ip address. Double quotes around the parameter are used to designate the string format. The longest supported string is 4 characeters long. Be sure and single quote or 'escape' the double quotes so that the shell doesn't gooble up the delimiters. <p>This option sets a global Source identifier that can be overriden by specific -i options.</p>  <pre>   argus -e '&quot;arg1&quot;'
   argus -e \&quot;arg2\&quot;</pre>  </dd> 
<dt><b>-E</b><i>days</i></dt> 
<dd>Check out a license and cache locally for the specified number of days. Any positive integer is valid but the license server may impose a limit on this value. If the value is zero (0) or the option is not specified, a floating license is requested for the duration of the process.</dd> 
<dt><b>-f</b></dt> 
<dd>When reading packets from a packet capture file, the -f option causes argus to not stop when end of file is reached, but rather to wait for additional packets to be appended to the input. The -f option is ignored if the standard input is a pipe, but not if it is a FIFO.  </dd> 
<dt><b>-F</b></dt> 
<dd>Use <i>conffile</i> as a source of configuration information. Options set in this file override any other specification, and so this is the last word on option values.</dd> 
<dt><b>-g</b></dt> 
<dd>&lt;group&gt; Specify a group name to change to after privilege access is complete.</dd> 
<dt><b>-h</b></dt> 
<dd>Print an explanation of all the arguments.</dd> 
<dt><b>-i</b></dt> 
<dd>&lt;interface&gt; Specify the physical network <b>&lt;interface&gt;</b> to be audited. The default is the first network interface that is up and running. <p>The syntax for specifying the interface is the same format used in the argus.conf.5 file. The optional source id specification can be an IPv4 address, an integer, or a string denoted using double quotes.</p> <pre>  -i interface[/srcid]
  -i all[/srcid]
  -i dup:en0,en1/&quot;ap01&quot;               ( en0 and en1 are in ingress and egress interfaces )
  -i bond:en0,en1/2.3.4.5             ( en0 and en1 are bonded interfaces )
  -i en0 en1                          ( equivalent '-i bond:en0,en1' )
  -i dup:[bond:en0,en1],en2/3         ( in this case 3 is the srcid )
  -i en0/&quot;en0&quot; -i en1/&quot;en1&quot;           ( equivalent '-i ind:en0/srcid,en1/srcid' )</pre> </dd> 
<dt><b>-J </b></dt> 
<dd>Generate packet peformance data in each audit record.</dd> 
<dt><b>-k &lt;level&gt;</b></dt> 
<dd>Specify the log level when sending messages to the terminal. The value must be an integer in the range 0..7. These correspond to the eight syslog levels LOG_EMERG through LOG_DEBUG. The default level is LOG_WARNING.</dd> 
<dt><b>-M</b></dt> 
<dd>&lt;secs&gt; Specify the interval in &lt;secs&gt; of argus status records. These records are used to report the internal status of argus itself. The default is 300 seconds.</dd> 
<dt><b>-m</b></dt> 
<dd>Provide MAC addresses information in <b>argus</b> records.</dd> 
<dt><b>-N &lt;packet count&gt;|&lt;packet range&gt;</b></dt> 
<dd>Specify the number of packets to process. You can give an absolute number, or a range with the syntax &quot;start-stop&quot;. Examples are: <br/> -N 27 - read the first 27 packets. <br/> -N 1034-1434 - read 100 packets starting with 1034.</dd> 
<dt><b>-O</b></dt> 
<dd>Turn off Berkeley Packet Filter optimizer. No reason to do this unless you think the optimizer generates bad code.</dd> 
<dt><b>-p</b></dt> 
<dd>Do not set the physical network interface in promiscuous mode. If the interface is already in promiscuous mode, this option may have no effect. Do this to audit only the traffic coming to and from the system argus is running on.</dd> 
<dt><b>-P</b></dt> 
<dd>&lt;portnum&gt; Specifies the <b>&lt;portnum&gt;</b> for remote client connection. The default is to not support remote access. Setting the value to zero (0) will forceably turn off the facility.</dd> 
<dt><b>-r &lt;[type:]file [type:]file ... &gt;</b></dt> 
<dd>Read from <b>tcpdump(1) ,</b> <b>snoop(1)</b> or <b>NLANR's Moat Time Sequence Header</b> (tsh) packet capture files. If the packet capture file is a <b>tsh</b> format file, then the <b>-t</b> option must also be used. The file &quot;-&quot; specifies stdin as the source of packets. <p>The <b>type</b> provides the opportunity to specify what type of packet source to expect and process. Supported types are '' (default) and 'cisco', where argus will process the payload of packets as netflow records, when found.</p> <p>Argus will read from only one input packet file at a time, and will open the files in lexigraphic order. Care should be taken to ensure that the timestamps in the packets are ordered, or unexpected behavior may result. If the <b>-r</b> option is specified, <b>argus</b> will not put down a <b><a href="/docs/linux/man/2-listen/">listen</a>(2)</b> to support remote access.</p> </dd> 
<dt><b>-R</b></dt> 
<dd>Generate argus records such that response times can be derived from transaction data.</dd> 
<dt><b>-s</b></dt> 
<dd>&lt;bytes&gt; Specify the packet snaplen.</dd> 
<dt><b>-S</b></dt> 
<dd>&lt;secs&gt; Specify the status reporting interval in &lt;secs&gt; for all traffic flows.</dd> 
<dt><b>-t</b></dt> 
<dd>Indicate that the expected packet capture input file is a <b>NLANR's Moat Time Sequence Header</b> (tsh) packet capture file.</dd> 
<dt><b>-T timescale</b></dt> 
<dd>Specify a playback timescale for realtime processing of input packets.</dd> 
<dt><b>-u</b></dt> 
<dd>&lt;user&gt; Specify an account name to change to after privilege access is complete.</dd> 
<dt><b>-U</b></dt> 
<dd>Specify the number of user bytes to capture.</dd> 
<dt><b>-w</b></dt> 
<dd>&lt;file | stream [&quot;filter&quot;]&gt; Append transaction status records to <i>output-file</i> or write records to the URL based stream. Supported stream URLs are 'argus-udp://host[:port]', where the default port is 561. An <i>output-file</i> of '-' directs <b>argus</b> to write the resulting <i>argus-file</i> output to <i>stdout</i>.</dd> 
<dt><b>-X</b></dt> 
<dd>Clear existing argus configuration. This removes any initialization done prior to encountering this flag. Allows you to eliminate the effects of the <i>/etc/argus.conf</i> file, or any argus.conf files that may have been loaded.</dd> 
<dt><b>-Z</b></dt> 
<dd>Collect packet size information. This options turns on packet size reporting for all flows. Argus will provide the mean, max, min and standard deviation of the packet sizes seen during the flow status interval.</dd> 
<dt><b><i>expression</i></b></dt> 
<dd>This <b>tcpdump(1)</b> expression specifies which transactions will be selected. If no <i>expression</i> is given, all transactions are selected. Otherwise, only transactions for which <i>expression</i> is `true' will be dumped. For a complete <i>expression</i> format description, please refer to the <b>tcpdump(1)</b> man page.  </dd>
</dl> <h2>SIGNALS</h2>
<p><b>Argus</b> catches a number of <b><a href="/docs/linux/man/3-signal/">signal</a>(3)</b> events. The three signals <b>SIGHUP</b>, <b>SIGINT</b>, and <b>SIGTERM</b> cause <b>argus</b> to exit, writing TIMEDOUT status records for all currently active transactions. The signal <b>SIGUSR1</b> will turn on <b>debug</b> reporting, and subsequent <b>SIGUSR1</b> signals, will increment the <b>debug-level</b>. The signal <b>SIGUSR2</b> will cause <b>argus</b> to turn off all <b>debug</b> reporting.</p>
 <h2>FILES</h2>
<pre>/etc/argus.conf         - argus daemon configuration file 
/var/run/argus.#.#.pid  - PID file </pre>
 <h2>EXAMPLES</h2>
<p>Run <b>argus</b> as a daemon, writing all its transaction status reports to <i>output-file</i>. This is the typical mode.</p> <pre><b>argus -d -e `hostname` -w </b><i>output-file</i><b></b></pre> <p>If ICMP traffic is not of interest to you, you can filter out ICMP packets on input.</p> <pre><b>argus -w </b><i>output-file</i><b> - ip and not icmp</b></pre> <p>Argus supports both input filtering and output filtering, and argus supports multiple output streams, each with their own independant filters. Output streams can be written to udp based sockets, to unicast or multicast addresses.</p>
<p>If you are interested in tracking IP traffic only (input filter) and want to report ICMP traffic to one output stream, and all other IP traffic in another output stream.</p> <pre><b>argus -w </b><i>argus-udp://224.0.20.21:561</i><b> &quot;icmp&quot; \</b>
<b>      -w </b><i>argus-udp://224.0.20.21:562</i><b> &quot;not icmp&quot; - ip</b></pre> <p>Audit the network activity that is flowing between the two gateway routers, whose ethernet addresses are 00:08:03:2D:42:01 and 00:00:0C:18:29:F1. Without specifying an <i>output-file</i>, it is assumed that the transaction status reports will be written to a remote client. In this case we have changed the port that the remote client will use to port 430/tcp.</p> <pre><b>argus -P 430 ether host (0:8:3:2d:42:1 and 0:0:c:18:29:f1)</b> &amp;</pre> <p>Audit each individual ICMP ECHO transaction from data in &lt;dir&gt;. You would do this to gather Round Trip Time (RTT) data within your network. Append the output to <i>output-file</i>.</p> <pre><b>argus -R dir -w </b><i>output-file</i><b> &quot;echo&quot; - icmp</b></pre> <p>Audit all NFS transactions involving the server <i>fileserver</i> and increase the reporting interval to 3600 seconds (to provide high data reduction). Append the output to <i>output-file</i>.</p> <pre><b>argus -S 3600 -w </b><i>output-file</i><b> - host fileserver and udp and port 2049</b><i> &amp;</i></pre> <p>Import flow data from pcap file containing Cisco flow data packets. Write output to stdout, to a <i>ra.1</i> instance.</p> <pre><b>argus -r </b><i>cisco:pcap-file</i><b> -w - | ra </b>
</pre> <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com)</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5), <b><a href="/docs/linux/man/5-hosts_options/">hosts_options</a></b>(5), <b><a href="/docs/linux/man/8-tcpd/">tcpd</a></b>(8), <b>tcpdump</b>(1)</p>
