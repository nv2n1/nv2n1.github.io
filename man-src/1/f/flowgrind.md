---
title: "flowgrind(1)"
name: "flowgrind"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flowgrind/"
description: "flowgrind – advanced TCP traffic generator for Linux, FreeBSD, and Mac OS X"
---

<p>flowgrind – advanced TCP traffic generator for Linux, FreeBSD, and Mac OS X</p>
 <h2>SYNOPSIS</h2>
<pre><code>flowgrind [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>flowgrind</b> is an advanced TCP traffic generator for testing and benchmarking Linux, FreeBSD, and Mac OS X TCP/IP stacks. In contrast to other performance measurement tools it features a distributed architecture, where throughput and other metrics are measured between arbitrary flowgrind server processes, flowgrind daemon <b>flowgrindd</b>(1).</p>
<p>Flowgrind measures besides goodput (throughput), the application layer interarrival time (IAT) and round-trip time (RTT), blockcount and network transactions/s. Unlike most cross-platform testing tools, flowgrind collects and reports the TCP metrics returned by the TCP_INFO socket option, which are usually internal to the TCP/IP stack. On Linux and FreeBSD this includes among others the kernel's estimation of the end-to-end RTT, the size of the TCP congestion window (CWND) and slow start threshold (SSTHRESH).</p>
<p>Flowgrind has a distributed architecture. It is split into two components: the flowgrind daemon, <b>flowgrindd</b>(1), and the <b>flowgrind</b> controller. Using the controller, flows between any two systems running the flowgrind daemon can be setup (third party tests). At regular intervals during the test the controller collects and displays the measured results from the daemons. It can run multiple flows at once with the same or different settings and individually schedule every one. Test and control connection can optionally be diverted to different interfaces.</p>
<p>The traffic generation itself is either bulk transfer, rate-limited, or sophisticated request/response tests. Flowgrind uses libpcap to automatically dump traffic for qualitative analysis.</p>
 <h2>OPTIONS</h2>
<p>They are two important groups of options: controller options and flow options. Like the name suggests, controller options apply globally and potentially affect all flows, while flow-specific options only apply to the subset of flows selected using the <b>-F</b> option.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
 <h3>General options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b>[=<i>WHAT</i>]</dt> 
<dd>display help and exit. Optional WHAT can either be 'socket' for help on socket options or 'traffic' traffic generation help</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version information and exit  </dd>
</dl> <h3>Controller options</h3>
<dl> 
<dt><b>-c</b>, <b>--show-colon</b>=<i>TYPE</i>[,<i>TYPE</i>]...</dt> 
<dd>display intermediated interval report column TYPE in output. Allowed values for TYPE are: 'interval', 'through', 'transac', 'iat', 'kernel' (all show per default), and 'blocks', 'rtt', 'delay' (optional)</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>increase debugging verbosity. Add option multiple times to increase the verbosity</dd> 
<dt><b>-e</b>, <b>--dump-prefix</b>=<i>PRE</i></dt> 
<dd>prepend prefix PRE to dump filename (default: &quot;flowgrind-&quot;)</dd> 
<dt><b>-i</b>, <b>--report-interval=</b><i>#</i>.<i>#</i></dt> 
<dd>reporting interval, in seconds (default: 0.05s)</dd> 
<dt><b>--log-file</b>[=<i>FILE</i>]</dt> 
<dd>write output to logfile FILE (default: flowgrind-'timestamp'.log)</dd> 
<dt><b>-m</b></dt> 
<dd>report throughput in 2**20 bytes/s (default: 10**6 bit/s)</dd> 
<dt><b>-n</b>, <b>--flows=</b><i>#</i></dt> 
<dd>number of test flows (default: 1)</dd> 
<dt><b>-o</b></dt> 
<dd>overwrite existing log files (default: don't)</dd> 
<dt><b>-p</b></dt> 
<dd>don't print symbolic values (like INT_MAX) instead of numbers</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>be quiet, do not log to screen (default: off)</dd> 
<dt><b>-s</b>, <b>--tcp-stack</b>=<i>TYPE</i></dt> 
<dd>don't determine unit of source TCP stacks automatically. Force unit to TYPE, where TYPE is 'segment' or 'byte'</dd> 
<dt><b>-w</b></dt> 
<dd>write output to logfile (same as <b>--log-file</b>)  </dd>
</dl> <h3>Flow options</h3>
<p>All flows have two endpoints, a source and a destination. The distinction between source and destination endpoints only affects connection establishment. When starting a flow the destination endpoint listens on a socket and the source endpoint connects to it. For the actual test this makes no difference, both endpoints have exactly the same capabilities. Data can be sent in either direction and many settings can be configured individually for each endpoint.</p>
<p>Some of these options take the flow endpoint as argument, denoted by 'x' in the option syntax. 'x' needs to be replaced with either 's' for the source endpoint, 'd' for the destination endpoint or 'b' for both endpoints. To specify different values for each endpoints, separate them by comma. For instance <b>-W</b> s=8192,d=4096 sets the advertised window to 8192 at the source and 4096 at the destination.</p>

<dl> 
<dt><b>-A </b><i>x</i></dt> 
<dd>use minimal response size needed for RTT calculation <br/> (same as <b>-G</b> s=p:C:40)</dd> 
<dt><b>-B </b><i>x</i>=<i>#</i></dt> 
<dd>set requested sending buffer, in bytes</dd> 
<dt><b>-C </b><i>x</i></dt> 
<dd>stop flow if it is experiencing local congestion</dd> 
<dt><b>-D </b><i>x</i>=<i>DSCP</i></dt> 
<dd>DSCP value for type-of-service (TOS) IP header byte</dd> 
<dt><b>-E</b></dt> 
<dd>enumerate bytes in payload instead of sending zeros</dd> 
<dt><b>-F</b> <i>#</i>[,<i>#</i>]...</dt> 
<dd>Flow options following this option apply only to the given flow IDs. Useful in combination with <b>-n</b> to set specific options for certain flows. Numbering starts with 0, so <b>-F</b> 1 refers to the second flow. With -1 all flow can be referred</dd> 
<dt><b>-G</b> <i>x</i>=(<i>q</i>|<i>p</i>|<i>g</i>):(<i>C</i>|<i>U</i>|<i>E</i>|<i>N</i>|<i>L</i>|<i>P</i>|<i>W</i>):<i>#1</i>:[<i>#2</i>]</dt> 
<dd>activate stochastic traffic generation and set parameters according to the used distribution. For additional information see section 'Traffic Generation Option'</dd> 
<dt><b>-H</b> <i>x</i>=<i>HOST</i>[/<i>CONTROL</i>[:<i>PORT</i>]]</dt> 
<dd>test from/to HOST. Optional argument is the address and port for the CONTROL connection to the same host. An endpoint that isn't specified is assumed to be localhost</dd> 
<dt><b>-J </b><i>#</i></dt> 
<dd>use random seed # (default: read <i>/dev/urandom</i>)</dd> 
<dt><b>-I</b></dt> 
<dd>enable one-way delay calculation (no clock synchronization)</dd> 
<dt><b>-L</b></dt> 
<dd>call connect() on test socket immediately before starting to send data (late connect). If not specified the test connection is established in the preparation phase before the test starts</dd> 
<dt><b>-M</b> <i>x</i></dt> 
<dd>dump traffic using libpcap. <b>flowgrindd</b>(1) must be run as root</dd> 
<dt><b>-N</b></dt> 
<dd>shutdown() each socket direction after test flow</dd> 
<dt><b>-O</b> <i>x</i>=<i>OPT</i></dt> 
<dd>set socket option OPT on test socket. For additional information see section 'Socket Options'</dd> 
<dt><b>-P</b> <i>x</i></dt> 
<dd>do not iterate through select() to continue sending in case block size did not suffice to fill sending queue (pushy)</dd> 
<dt><b>-Q</b></dt> 
<dd>summarize only, no intermediated interval reports are computed (quiet)</dd> 
<dt><b>-R</b> <i>x</i>=<i>#</i>.<i>#</i>(<i>z</i>|<i>k</i>|<i>M</i>|<i>G</i>)(<i>b</i>|<i>B</i>)</dt> 
<dd>send at specified rate per second, where: z = 2**0, k = 2**10, M = 2**20, G = 2**30, and b = bits/s (default), B = bytes/s</dd> 
<dt><b>-S </b><i>x</i>=<i>#</i></dt> 
<dd>set block (message) size, in bytes (same as <b>-G</b> s=q:C:#)</dd> 
<dt><b>-T</b> <i>x</i>=<i>#</i>.<i>#</i></dt> 
<dd>set flow duration, in seconds (default: s=10,d=0)</dd> 
<dt><b>-U </b><i>x</i>=<i>#</i></dt> 
<dd>set application buffer size, in bytes (default: 8192) truncates values if used with stochastic traffic generation</dd> 
<dt><b>-W </b><i>x</i>=<i>#</i></dt> 
<dd>set requested receiver buffer (advertised window), in bytes</dd> 
<dt><b>-Y </b><i>x</i>=<i>#</i>.<i>#</i></dt> 
<dd>set initial delay before the host starts to send, in seconds  </dd>
</dl> <h2>TRAFFIC GENERATION OPTION</h2>
<p>Via option <b>-G</b> flowgrind supports stochastic traffic generation, which allows to conduct besides normal bulk also advanced rate-limited and request-response data transfers.</p>
<p>The stochastic traffic generation option <b>-G</b> takes the flow endpoint as argument, denoted by 'x' in the option syntax. 'x' needs to be replaced with either 's' for the source endpoint, 'd' for the destination endpoint or 'b' for both endpoints. However, please note that bidirectional traffic generation can lead to unexpected results. To specify different values for each endpoints, separate them by comma.</p>
<p><b>-G</b> <i>x</i>=(<i>q</i>|<i>p</i>|<i>g</i>):(<i>C</i>|<i>U</i>|<i>E</i>|<i>N</i>|<i>L</i>|<i>P</i>|<i>W</i>):<i>#1</i>:[<i>#2</i>]</p>
<dl> 
 
<dd>Flow parameter:</dd>
</dl> <dl> 
<dt><i>q</i></dt> 
<dd>request size (in bytes)</dd> 
<dt><i>p</i></dt> 
<dd>response size (in bytes)</dd> 
<dt><i>g</i></dt> 
<dd>request interpacket gap (in seconds)</dd>
<dd>Distributions:</dd></dl> <dl> 
<dt><i>C</i></dt> 
<dd>constant (<i>#1</i>: value, <i>#2</i>: not used)</dd> 
<dt><i>U</i></dt> 
<dd>uniform (<i>#1</i>: min, <i>#2</i>: max)</dd> 
<dt><i>E</i></dt> 
<dd>exponential (<i>#1</i>: lamba - lifetime, <i>#2</i>: not used)</dd> 
<dt><i>N</i></dt> 
<dd>normal (<i>#1</i>: mu - mean value, <i>#2</i>: sigma_square - variance)</dd> 
<dt><i>L</i></dt> 
<dd>lognormal (<i>#1</i>: zeta - mean, <i>#2</i>: sigma - std dev)</dd> 
<dt><i>P</i></dt> 
<dd>pareto (<i>#1</i>: k - shape, <i>#2</i>: x_min - scale)</dd> 
<dt><i>W</i></dt> 
<dd>weibull (<i>#1</i>: lambda - scale, <i>#2</i>: k - shape)</dd>
<dd>Advanced distributions like weibull are only available if flowgrind is compiled with libgsl support.</dd></dl>
<dl> 
<dt><b>-U </b><i>#</i></dt> 
<dd>specify a cap for the calculated values for request and response sizes, needed because the advanced distributed values are unbounded, but we need to know the buffersize (it's not needed for constant values or uniform distribution). Values outside the bounds are recalculated until a valid result occurs but at most 10 times (then the bound value is used)  </dd>
</dl> <h2>SOCKET OPTION</h2>
<p>Flowgrind allows to set the following standard and non-standard socket options via option <b>-O</b>.</p>
<p>All socket options take the flow endpoint as argument, denoted by 'x' in the option syntax. 'x' needs to be replaced with either 's' for the source endpoint, 'd' for the destination endpoint or 'b' for both endpoints. To specify different values for each endpoints, separate them by comma. Moreover, it is possible to repeatedly pass the same endpoint in order to specify multiple socket options.</p>
 <h3>Standard socket options</h3>
<dl> 
<dt><b>-O</b> <i>x</i>=TCP_CONGESTION=<i>ALG</i></dt> 
<dd>set congestion control algorithm ALG on test socket</dd> 
<dt><b>-O</b> <i>x</i>=TCP_CORK</dt> 
<dd>set TCP_CORK on test socket</dd> 
<dt><b>-O</b> <i>x</i>=TCP_NODELAY</dt> 
<dd>disable nagle algorithm on test socket</dd> 
<dt><b>-O</b> <i>x</i>=SO_DEBUG</dt> 
<dd>set SO_DEBUG on test socket</dd> 
<dt><b>-O</b> <i>x</i>=IP_MTU_DISCOVER</dt> 
<dd>set IP_MTU_DISCOVER on test socket if not already enabled by system default</dd> 
<dt><b>-O</b> <i>x</i>=ROUTE_RECORD</dt> 
<dd>set ROUTE_RECORD on test socket</dd>
</dl> <h3>Non-standard socket options</h3>
<dl> 
<dt><b>-O</b> <i>x</i>=TCP_MTCP</dt> 
<dd>set TCP_MTCP (15) on test socket</dd> 
<dt><b>-O</b> <i>x</i>=TCP_ELCN</dt> 
<dd>set TCP_ELCN (20) on test socket</dd> 
<dt><b>-O</b> <i>x</i>=TCP_LCD</dt> 
<dd>set TCP_LCD (21) on test socket  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>flowgrind</b></dt> 
<dd>testing localhost IPv4 TCP performance with default settings, same as flowgrind -H b=127.0.0.1 -T s=10,d=0. The flowgrind daemon needs to be run on localhost</dd> 
<dt><b>flowgrind -H b=::1/127.0.0.1</b></dt> 
<dd>same as above, but testing localhost IPv6 TCP performance with default settings</dd> 
<dt><b>flowgrind -H s=host1,d=host2</b></dt> 
<dd>bulk TCP transfer between host1 and host2. Host1 acts as source, host2 as destination endpoint. Both endpoints need to be run the flowgrind daemon. The default flow options are used, with a flow duration of 10 seconds and a data stream from host1 to host2</dd> 
<dt><b>flowgrind -H s=host1,d=host2 -T s=0,d=10</b></dt> 
<dd>same as the above but instead with a flow sending data for 10 seconds from host2 to host1</dd> 
<dt><b>flowgrind -n 2 -F 0 -H s=192.168.0.1,d=192.168.0.69 -F 1 -H s=10.0.0.1,d=10.0.0.2</b></dt> 
<dd>setup two parallel flows, first flow between 192.168.0.1 and 192.168.0.69, second flow between 10.0.0.1 to 10.0.0.2</dd> 
<dt><b>flowgrind -p -H s=10.0.0.100/192.168.1.100,d=10.0.0.101/192.168.1.101 -A s</b></dt> 
<dd>setup one flow between 10.0.0.100 and 10.0.0.101 and use 192.168.1.x IP addresses for controll traffic. Activate minimal response for RTT calculation</dd> 
<dt><b>flowgrind -i 0.001 -T s=1 | egrep ^S | gnuplot -persist -e 'plot &quot;-&quot; using 3:5 with lines title &quot;Throughput&quot; '</b></dt> 
<dd>setup one flow over loopback device and plot the data of the sender with the help of gnuplot</dd> 
<dt><b>flowgrind -G s=q:C:400 -G s=p:N:2000:50 -G s=g:U:0.005:0.01 -U 32000</b></dt> 
<dd>-G s=q:C:400 : use constant request size of 400 bytes <br/> -G s=p:N:2000:50 : use normal distributed response size with mean 2000 bytes and variance 50 <br/> -G s=g:U:0.005:0.01 : use uniform distributed interpacket gap with min 0.005s and and max 10ms <br/> -U 32000: truncate block sizes at 32 kbytes (needed for normal distribution)  </dd>
</dl> <h2>TRAFFIC SCENARIOS</h2>
<p>The following examples demonstrate how flowgrind's traffic generation capability can be used. These have been incorporated in different tests for flowgrind and have been proven meaningful. However, as Internet traffic is diverse, there is no guarantee that these are appropriate in every situation.</p>
 <h3>Request Response Style (HTTP)</h3>
<dl> 
<dt>This scenario is based on the work in http://www.3gpp2.org/Public_html/specs/C.R1002-0_v1.0_041221.pdf.</dt> 
 
<dt><b>flowgrind -M s -G s=q:C:350 -G s=p:L:9055:115.17 -U 100000</b></dt> 
<dd>-r 42: use random seed 42 to make measurements reproducible <br/> -M s: dump traffic on sender side <br/> -G s=q:C:350 : use constant requests size 350 bytes <br/> -G s=p:L:9055:115 : use lognormal distribution with mean 9055 and variance 115 for response size <br/> -U 100000: Truncate response at 100 kbytes</dd>
</dl>
<p>For this scenario we recommend to focus on RTT (lower values are better) and Network Transactions/s as metric (higher values are better).</p>
 <h3>Interactive Session (Telnet)</h3>
<dl> 
<dt>This scenario emulates a telnet session.</dt> 
 
<dt><b>flowgrind -G s=q:U:40:10000 -G s=q:U:40:10000 -O b=TCP_NODELAY</b></dt> 
<dd>-G s=q:U:40:10000 -G s=q:U:40:10000 : use uniform distributed request and response size between 40B and 10kB <br/> -O b=TCP_NODELAY: set socket options TCP_NODELAY as used by telnet applications</dd>
</dl>
<p>For this scenario RTT (lower is better) and Network Transactions/s are useful metrics (higher is better).</p>
 <h3>Rate Limited (Streaming Media)</h3>
<dl> 
<dt>This scenario emulates a video stream transfer with a bitrate of 800 kbit/s.</dt> 
 
<dt><b>flowgrind -G s=q:C:800 -G s=g:N:0.008:0.001</b></dt> 
<dd>Use normal distributed interpacket gap with mean 0.008 and a small variance (0.001). In conjunction with a request size of 800 bytes an average bitrate of approx 800 kbit/s is achieved. The variance is added to emulate a variable bitrate like it's used in todays video codecs.</dd>
</dl>
<p>For this scenario the IAT (lower is better) and minimal throughput (higher is better) are interesting metrics.</p>
 <h2>OUTPUT COLUMNS</h2> <h3>Flow/endpoint identifiers</h3>
<dl> 
<dt><b>#</b></dt> 
<dd>flow endpoint, either 'S' for source or 'D' for destination</dd> 
<dt><b>ID</b></dt> 
<dd>numerical flow identifier</dd> 
<dt><b>begin</b> and <b>end</b></dt> 
<dd>boundaries of the measurement interval in seconds. The time shown is the elapsed time since receiving the RPC message to start the test from the daemons point of view  </dd>
</dl> <h3>Application layer metrics</h3>
<dl> 
<dt><b>through</b></dt> 
<dd>transmitting goodput of the flow endpoint during this measurement interval, measured in Mbit/s (default) or MB/s (<b>-m</b>)</dd> 
<dt><b>transac</b></dt> 
<dd>number of successfully received response blocks per second (we call it network transactions/s)</dd> 
<dt><b>requ/resp</b></dt> 
<dd>number of request and response block sent during this measurement interval (column disabled by default)</dd> 
<dt><b>IAT</b></dt> 
<dd>block inter-arrival time (IAT). Together with the minimum and maximum the arithmetic mean for that specific measurement interval is displayed. If no block is received during report interval, 'inf' is displayed.</dd> 
<dt><b>DLY</b> and <b>RTT</b></dt> 
<dd>1-way and 2-way block delay respectively the block latency and the block round-trip time (RTT). For both delays the minimum and maximum encountered values in that measurement interval are displayed together with the arithmetic mean. If no block, respectively block acknowledgment is arrived during that report interval, 'inf' is displayed. Both, the 1-way and 2-way block delay are disabled by default (see option <b>-I</b> and <b>-A</b>).  </dd>
</dl> <h3>Kernel metrics (TCP_INFO)</h3>
<p>All following TCP specific metrics are obtained from the kernel through the TCP_INFO socket option at the <i>end</i> of every report interval. The sampling rate can be changed via option <b>-i</b>.</p>
<dl> 
<dt><b>cwnd</b> (tcpi_cwnd)</dt> 
<dd>size of TCP congestion window (CWND) in number of segments (Linux) or bytes (FreeBSD)</dd> 
<dt><b>ssth</b> (tcpi_snd_sshtresh)</dt> 
<dd>size of the slow-start threshold in number of segments (Linux) or bytes (FreeBSD)</dd> 
<dt><b>uack</b> (tcpi_unacked)</dt> 
<dd>number of currently unacknowledged segments, i.e., number of segments in flight (FlightSize) (Linux only)</dd> 
<dt><b>sack</b> (tcpi_sacked)</dt> 
<dd>number of selectively acknowledged segments (Linux only)</dd> 
<dt><b>lost</b> (tcpi_lost)</dt> 
<dd>number of segments assumed lost (Linux only)</dd> 
<dt><b>retr</b> (tcpi_retrans)</dt> 
<dd>number of unacknowledged retransmitted segments (Linux only)</dd> 
<dt><b>tret</b> (tcpi_retransmits)</dt> 
<dd>number of retransmissions triggered by a retransmission timeout (RTO) (Linux only)</dd> 
<dt><b>fack</b> (tcpi_fackets)</dt> 
<dd>number of segments between SND.UNA and the highest selectively acknowledged sequence number (SND.FACK) (Linux only)</dd> 
<dt><b>reor</b> (tcpi_reordering)</dt> 
<dd>segment reordering metric. The Linux kernel can detect and cope with reordering without significant loss of performance if the distance a segment gets displaced does not exceed the reordering metric (Linux only)</dd> 
<dt><b>rtt</b> (tcpi_rtt) and <b>rttvar</b> (tcpi_rttvar)</dt> 
<dd>TCP round-trip time and its variance given in ms</dd> 
<dt><b>rto</b> (tcpi_rto)</dt> 
<dd>the retransmission timeout given in ms</dd> 
<dt><b>bkof</b> (tcpi_backoff)</dt> 
<dd>number of RTO backoffs (Linux only)</dd> 
<dt><b>ca state</b> (tcpi_ca_state)</dt> 
<dd>internal state of the TCP congestion control state machine as implemented in the Linux kernel. Can be one of <i>open</i>, <i>disorder</i>, <i>cwr</i>, <i>recovery</i> or <i>loss</i> (Linux only)</dd>
</dl> <dl> 
<dt><b>Open</b></dt> 
<dd>is the normal state. It indicates that no duplicate acknowledgment (ACK) is received and no segment is considered lost</dd> 
<dt><b>Disorder</b></dt> 
<dd>is entered upon the reception of the first consecutive duplicate ACK or selective acknowledgment (SACK)</dd> 
<dt><b>CWR</b></dt> 
<dd>is entered when a notification from Explicit Congestion Notification (ECN) is received</dd> 
<dt><b>Recovery</b></dt> 
<dd>is entered when three duplicate ACKs or a equivalent number of SACKs are received. In this state congestion control and loss recovery procedures like Fast Retransmit and Fast Recovery (RFC 5861) are executed</dd> 
<dt><b>Loss</b></dt> 
<dd>is entered if the RTO expires. Again congestion control and loss recovery procedures are executed</dd>
</dl> <dl> 
<dt><b>smss</b> and <b>pmtu</b></dt> 
<dd>sender maximum segment size and path maximum transmission unit in bytes  </dd>
</dl> <h3>Internal flowgrind state (only enabled in debug builds)</h3>
<dl> 
<dt><b>status</b></dt> 
<dd>state of the flow inside flowgrind for diagnostic purposes. It is a tuple of two values, the first for sending and the second for receiving. Ideally the states of both the source and destination endpoints of a flow should be symmetrical but since they are not synchronized they may not change at the same time. The possible values are:</dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>Direction completed sending/receiving</dd> 
<dt><b>d</b></dt> 
<dd>Waiting for initial delay</dd> 
<dt><b>f</b></dt> 
<dd>Fault state</dd> 
<dt><b>l</b></dt> 
<dd>Active state, nothing yet transmitted or received</dd> 
<dt><b>n</b></dt> 
<dd>Normal activity, some data got transmitted or received</dd> 
<dt><b>o</b></dt> 
<dd>Flow has zero duration in that direction, no data is going to be exchanged</dd>
</dl>  <h2>AUTHORS</h2>
<p>Flowgrind was original started by Daniel Schaffrath. The distributed measurement architecture and advanced traffic generation were later on added by Tim Kosse and Christian Samsel. Currently, flowgrind is developed and maintained by Arnd Hannemann and Alexander Zimmermann.</p>
 <h2>BUGS</h2>
<p>The development and maintenance of flowgrind is primarily done via github &lt;<b>https://github.com/flowgrind/flowgrind</b>&gt;. Please report bugs via the issue webpage &lt;<b>https://github.com/flowgrind/flowgrind/issues</b>&gt;.</p>
 <h2>NOTES</h2>
<p>Output of flowgrind is <b>gnuplot</b> compatible, so you can easily plot flowlogs flowgrind's output (aka flowlogs)</p>
 <h2>SEE ALSO</h2>
<p><b>flowgrindd</b>(1), <b>flowgrind-stop</b>(1), <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1)</p>
