---
title: "siftr(4)"
name: "siftr"
section: "4"
letter: "s"
url: "/docs/linux/man/4-siftr/"
description: "SIFTR – Statistical Information For TCP Research"
---

<p><code>SIFTR</code> – Statistical Information For TCP Research</p> <h2>SYNOPSIS</h2>
<p>To load the driver as a module at run-time, run the following command as root:</p><pre><code>kldload siftr</code></pre><p>Alternatively, to load the driver as a module at boot time, add the following line into the <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) file:</p><pre><code>siftr_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>SIFTR</code> (<i>S</i>tatistical <i>I</i>nformation <i>F</i>or <i>T</i>CP <i>R</i>esearch) kernel module logs a range of statistics on active TCP connections to a log file. It provides the ability to make highly granular measurements of TCP connection state, aimed at system administrators, developers and researchers.</p> <h3>Compile-time Configuration</h3>
<p>The default operation of <code>SIFTR</code> is to capture IPv4 TCP/IP packets. <code>SIFTR</code> can be configured to support IPv4 and IPv6 by uncommenting:</p> <pre>CFLAGS+=-DSIFTR_IPV6</pre> <p>in ⟨sys/modules/siftr/Makefile⟩ and recompiling.</p>
<p>In the IPv4-only (default) mode, standard dotted decimal notation (e.g. &quot;136.186.229.95&quot;) is used to format IPv4 addresses for logging. In IPv6 mode, standard dotted decimal notation is used to format IPv4 addresses, and standard colon-separated hex notation (see RFC 4291) is used to format IPv6 addresses for logging. Note that SIFTR uses uncompressed notation to format IPv6 addresses. For example, the address &quot;fe80::20f:feff:fea2:531b&quot; would be logged as &quot;fe80:0:0:0:20f:feff:fea2:531b&quot;.</p> <h3>Run-time Configuration</h3>
<p><code>SIFTR</code> utilises the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface to export its configuration variables to user-space. The following variables are available:</p> <dl> 
<dt><var>net.inet.siftr.enabled</var></dt> 
<dd>controls whether the module performs its measurements or not. By default, the value is set to 0, which means the module will not be taking any measurements. Having the module loaded with <var>net.inet.siftr.enabled</var> set to 0 will have no impact on the performance of the network stack, as the packet filtering hooks are only inserted when <var>net.inet.siftr.enabled</var> is set to 1.</dd>
</dl> <dl> 
<dt><var>net.inet.siftr.ppl</var></dt> 
<dd>controls how many inbound/outbound packets for a given TCP connection will cause a log message to be generated for the connection. By default, the value is set to 1, which means the module will log a message for every packet of every TCP connection. The value can be set to any integer in the range [1,2^32], and can be changed at any time, even while the module is enabled.</dd>
</dl> <dl> 
<dt><var>net.inet.siftr.logfile</var></dt> 
<dd>controls the path to the file that the module writes its log messages to. By default, the file /var/log/siftr.log is used. The path can be changed at any time, even while the module is enabled.</dd>
</dl> <dl> 
<dt><var>net.inet.siftr.genhashes</var></dt> 
<dd>controls whether a hash is generated for each TCP packet seen by <code>SIFTR</code>. By default, the value is set to 0, which means no hashes are generated. The hashes are useful to correlate which TCP packet triggered the generation of a particular log message, but calculating them adds additional computational overhead into the fast path.</dd>
</dl> <dl> 
<dt><var>net.inet.siftr.port_filter</var></dt> 
<dd>controls on which source or destination port siftr should capture <code>SIFTR</code>. By default, the value is set to 0, which means all ports are eligible for logging. Set to any other value, only packets where either the source or destination port is equal to this number are logged.</dd>
</dl> <h3>Log Format</h3>
<p>A typical <code>SIFTR</code> log file will contain 3 different types of log message. All messages are written in plain ASCII text.</p>
<p>Note: The &quot;\&quot; present in the example log messages in this section indicates a line continuation and is not part of the actual log message.</p>
<p>The first type of log message is written to the file when the module is enabled and starts collecting data from the running kernel. The text below shows an example module enable log. The fields are tab delimited key-value pairs which describe some basic information about the system.</p> <pre>enable_time_secs=1238556193    enable_time_usecs=462104 \
siftrver=1.2.2    hz=1000    tcp_rtt_scale=32 \
sysname=FreeBSD    sysver=604000    ipmode=4</pre> <p>Field descriptions are as follows:</p> <dl> 
<dt><var>enable_time_secs</var></dt> 
<dd>time at which the module was enabled, in seconds since the UNIX epoch.</dd>
</dl> <dl> 
<dt><var>enable_time_usecs</var></dt> 
<dd>time at which the module was enabled, in microseconds since enable_time_secs.</dd>
</dl> <dl> 
<dt><var>siftrver</var></dt> 
<dd>version of <code>SIFTR</code>.</dd>
</dl> <dl> 
<dt><var>hz</var></dt> 
<dd>tick rate of the kernel in ticks per second.</dd>
</dl> <dl> 
<dt><var>tcp_rtt_scale</var></dt> 
<dd>smoothed RTT estimate scaling factor.</dd>
</dl> <dl> 
<dt><var>sysname</var></dt> 
<dd>operating system name.</dd>
</dl> <dl> 
<dt><var>sysver</var></dt> 
<dd>operating system version.</dd>
</dl> <dl> 
<dt><var>ipmode</var></dt> 
<dd>IP mode as defined at compile time. An ipmode of &quot;4&quot; means IPv6 is not supported and IP addresses are logged in regular dotted quad format. An ipmode of &quot;6&quot; means IPv6 is supported, and IP addresses are logged in dotted quad or hex format, as described in the &quot;Compile-time Configuration&quot; subsection.</dd>
</dl> <p>The second type of log message is written to the file when a data log message is generated. The text below shows an example data log triggered by an IPv4 TCP/IP packet. The data is CSV formatted.</p> <pre>o,0xbec491a5,1238556193.463551,172.16.7.28,22,172.16.2.5,55931, \
1073725440,172312,6144,66560,66608,8,1,4,1448,936,1,996,255, \
33304,208,66608,0,208,0</pre> <p>Field descriptions are as follows:</p> <dl> 
<dt><var>1</var></dt> 
<dd>Direction of packet that triggered the log message. Either &quot;i&quot; for in, or &quot;o&quot; for out.</dd>
</dl> <dl> 
<dt><var>2</var></dt> 
<dd>Hash of the packet that triggered the log message.</dd>
</dl> <dl> 
<dt><var>3</var></dt> 
<dd>Time at which the packet that triggered the log message was processed by the pfil(9) hook function, in seconds and microseconds since the UNIX epoch.</dd>
</dl> <dl> 
<dt><var>4</var></dt> 
<dd>The IPv4 or IPv6 address of the local host, in dotted quad (IPv4 packet) or colon-separated hex (IPv6 packet) notation.</dd>
</dl> <dl> 
<dt><var>5</var></dt> 
<dd>The TCP port that the local host is communicating via.</dd>
</dl> <dl> 
<dt><var>6</var></dt> 
<dd>The IPv4 or IPv6 address of the foreign host, in dotted quad (IPv4 packet) or colon-separated hex (IPv6 packet) notation.</dd>
</dl> <dl> 
<dt><var>7</var></dt> 
<dd>The TCP port that the foreign host is communicating via.</dd>
</dl> <dl> 
<dt><var>8</var></dt> 
<dd>The slow start threshold for the flow, in bytes.</dd>
</dl> <dl> 
<dt><var>9</var></dt> 
<dd>The current congestion window for the flow, in bytes.</dd>
</dl> <dl> 
<dt><var>10</var></dt> 
<dd>The current bandwidth-controlled window for the flow, in bytes.</dd>
</dl> <dl> 
<dt><var>11</var></dt> 
<dd>The current sending window for the flow, in bytes. The post scaled value is reported, except during the initial handshake (first few packets), during which time the unscaled value is reported.</dd>
</dl> <dl> 
<dt><var>12</var></dt> 
<dd>The current receive window for the flow, in bytes. The post scaled value is always reported.</dd>
</dl> <dl> 
<dt><var>13</var></dt> 
<dd>The current window scaling factor for the sending window.</dd>
</dl> <dl> 
<dt><var>14</var></dt> 
<dd>The current window scaling factor for the receiving window.</dd>
</dl> <dl> 
<dt><var>15</var></dt> 
<dd>The current state of the TCP finite state machine, as defined in ⟨netinet/tcp_fsm.h⟩.</dd>
</dl> <dl> 
<dt><var>16</var></dt> 
<dd>The maximum segment size for the flow, in bytes.</dd>
</dl> <dl> 
<dt><var>17</var></dt> 
<dd>The current smoothed RTT estimate for the flow, in units of TCP_RTT_SCALE * HZ, where TCP_RTT_SCALE is a define found in tcp_var.h, and HZ is the kernel's tick timer. Divide by TCP_RTT_SCALE * HZ to get the RTT in secs. TCP_RTT_SCALE and HZ are reported in the enable log message.</dd>
</dl> <dl> 
<dt><var>18</var></dt> 
<dd>SACK enabled indicator. 1 if SACK enabled, 0 otherwise.</dd>
</dl> <dl> 
<dt><var>19</var></dt> 
<dd>The current state of the TCP flags for the flow. See ⟨netinet/tcp_var.h⟩ for information about the various flags.</dd>
</dl> <dl> 
<dt><var>20</var></dt> 
<dd>The current retransmission timeout length for the flow, in units of HZ, where HZ is the kernel's tick timer. Divide by HZ to get the timeout length in seconds. HZ is reported in the enable log message.</dd>
</dl> <dl> 
<dt><var>21</var></dt> 
<dd>The current size of the socket send buffer in bytes.</dd>
</dl> <dl> 
<dt><var>22</var></dt> 
<dd>The current number of bytes in the socket send buffer.</dd>
</dl> <dl> 
<dt><var>23</var></dt> 
<dd>The current size of the socket receive buffer in bytes.</dd>
</dl> <dl> 
<dt><var>24</var></dt> 
<dd>The current number of bytes in the socket receive buffer.</dd>
</dl> <dl> 
<dt><var>25</var></dt> 
<dd>The current number of unacknowledged bytes in-flight. Bytes acknowledged via SACK are not excluded from this count.</dd>
</dl> <dl> 
<dt><var>26</var></dt> 
<dd>The current number of segments in the reassembly queue.</dd>
</dl> <dl> 
<dt><var>27</var></dt> 
<dd>Flowid for the connection. A caveat: Zero '0' either represents a valid flowid or a default value when it's not being set. There is no easy way to differentiate without looking at actual network interface card and drivers being used.</dd>
</dl> <dl> 
<dt><var>28</var></dt> 
<dd>Flow type for the connection. Flowtype defines which protocol fields are hashed to produce the flowid. A complete listing is available in sys/mbuf.h under <code>M_HASHTYPE_*</code>.</dd>
</dl> <p>The third type of log message is written to the file when the module is disabled and ceases collecting data from the running kernel. The text below shows an example module disable log. The fields are tab delimited key-value pairs which provide statistics about operations since the module was most recently enabled.</p> <pre>disable_time_secs=1238556197    disable_time_usecs=933607 \
num_inbound_tcp_pkts=356    num_outbound_tcp_pkts=627 \
total_tcp_pkts=983    num_inbound_skipped_pkts_malloc=0 \
num_outbound_skipped_pkts_malloc=0    num_inbound_skipped_pkts_mtx=0 \
num_outbound_skipped_pkts_mtx=0    num_inbound_skipped_pkts_tcb=0 \
num_outbound_skipped_pkts_tcb=0    num_inbound_skipped_pkts_icb=0 \
num_outbound_skipped_pkts_icb=0    total_skipped_tcp_pkts=0 \
flow_list=172.16.7.28;22-172.16.2.5;55931,</pre> <p>Field descriptions are as follows:</p> <dl> 
<dt><var>disable_time_secs</var></dt> 
<dd>Time at which the module was disabled, in seconds since the UNIX epoch.</dd>
</dl> <dl> 
<dt><var>disable_time_usecs</var></dt> 
<dd>Time at which the module was disabled, in microseconds since disable_time_secs.</dd>
</dl> <dl> 
<dt><var>num_inbound_tcp_pkts</var></dt> 
<dd>Number of TCP packets that traversed up the network stack. This only includes inbound TCP packets during the periods when <code>SIFTR</code> was enabled.</dd>
</dl> <dl> 
<dt><var>num_outbound_tcp_pkts</var></dt> 
<dd>Number of TCP packets that traversed down the network stack. This only includes outbound TCP packets during the periods when <code>SIFTR</code> was enabled.</dd>
</dl> <dl> 
<dt><var>total_tcp_pkts</var></dt> 
<dd>The summation of num_inbound_tcp_pkts and num_outbound_tcp_pkts.</dd>
</dl> <dl> 
<dt><var>num_inbound_skipped_pkts_malloc</var></dt> 
<dd>Number of inbound packets that were not processed because of failed malloc() calls.</dd>
</dl> <dl> 
<dt><var>num_outbound_skipped_pkts_malloc</var></dt> 
<dd>Number of outbound packets that were not processed because of failed malloc() calls.</dd>
</dl> <dl> 
<dt><var>num_inbound_skipped_pkts_mtx</var></dt> 
<dd>Number of inbound packets that were not processed because of failure to add the packet to the packet processing queue.</dd>
</dl> <dl> 
<dt><var>num_outbound_skipped_pkts_mtx</var></dt> 
<dd>Number of outbound packets that were not processed because of failure to add the packet to the packet processing queue.</dd>
</dl> <dl> 
<dt><var>num_inbound_skipped_pkts_tcb</var></dt> 
<dd>Number of inbound packets that were not processed because of failure to find the TCP control block associated with the packet.</dd>
</dl> <dl> 
<dt><var>num_outbound_skipped_pkts_tcb</var></dt> 
<dd>Number of outbound packets that were not processed because of failure to find the TCP control block associated with the packet.</dd>
</dl> <dl> 
<dt><var>num_inbound_skipped_pkts_icb</var></dt> 
<dd>Number of inbound packets that were not processed because of failure to find the IP control block associated with the packet.</dd>
</dl> <dl> 
<dt><var>num_outbound_skipped_pkts_icb</var></dt> 
<dd>Number of outbound packets that were not processed because of failure to find the IP control block associated with the packet.</dd>
</dl> <dl> 
<dt><var>total_skipped_tcp_pkts</var></dt> 
<dd>The summation of all skipped packet counters.</dd>
</dl> <dl> 
<dt><var>flow_list</var></dt> 
<dd>A CSV list of TCP flows that triggered data log messages to be generated since the module was loaded. Each flow entry in the CSV list is formatted as &quot;local_ip;local_port-foreign_ip;foreign_port&quot;. If there are no entries in the list (i.e., no data log messages were generated), the value will be blank. If there is at least one entry in the list, a trailing comma will always be present.</dd>
</dl> <p>The total number of data log messages found in the log file for a module enable/disable cycle should equate to total_tcp_pkts - total_skipped_tcp_pkts.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>SIFTR</code> hooks into the network stack using the pfil(9) interface. In its current incarnation, it hooks into the AF_INET/AF_INET6 (IPv4/IPv6) pfil(9) filtering points, which means it sees packets at the IP layer of the network stack. This means that TCP packets inbound to the stack are intercepted before they have been processed by the TCP layer. Packets outbound from the stack are intercepted after they have been processed by the TCP layer.</p>
<p>The diagram below illustrates how <code>SIFTR</code> inserts itself into the stack.</p> <pre>----------------------------------
           Upper Layers
----------------------------------
    ^                       |
    |                       |
    |                       |
    |                       v
 TCP in                  TCP out
----------------------------------
    ^                      |
    |________     _________|
            |     |
            |     v
           ---------
           | SIFTR |
           ---------
            ^     |
    ________|     |__________
    |                       |
    |                       v
IPv{4/6} in            IPv{4/6} out
----------------------------------
    ^                       |
    |                       |
    |                       v
Layer 2 in             Layer 2 out
----------------------------------
          Physical Layer
----------------------------------</pre> <p><code>SIFTR</code> uses the alq(9) interface to manage writing data to disk.</p>
<p>At first glance, you might mistakenly think that <code>SIFTR</code> extracts information from individual TCP packets. This is not the case. <code>SIFTR</code> uses TCP packet events (inbound and outbound) for each TCP flow originating from the system to trigger a dump of the state of the TCP control block for that flow. With the PPL set to 1, we are in effect sampling each TCP flow's control block state as frequently as flow packets enter/leave the system. For example, setting PPL to 2 halves the sampling rate i.e., every second flow packet (inbound OR outbound) causes a dump of the control block state.</p>
<p>The distinction between interrogating individual packets versus interrogating the control block is important, because <code>SIFTR</code> does not remove the need for packet capturing tools like tcpdump(1). <code>SIFTR</code> allows you to correlate and observe the cause-and-affect relationship between what you see on the wire (captured using a tool like tcpdump(1)) and changes in the TCP control block corresponding to the flow of interest. It is therefore useful to use <code>SIFTR</code> and a tool like tcpdump(1) to gather the necessary data to piece together the complete picture. Use of either tool on its own will not be able to provide all of the necessary data.</p>
<p>As a result of needing to interrogate the TCP control block, certain packets during the lifecycle of a connection are unable to trigger a <code>SIFTR</code> log message. The initial handshake takes place without the existence of a control block and the final ACK is exchanged when the connection is in the TIMEWAIT state.</p>
<p><code>SIFTR</code> was designed to minimise the delay introduced to packets traversing the network stack. This design called for a highly optimised and minimal hook function that extracted the minimal details necessary whilst holding the packet up, and passing these details to another thread for actual processing and logging.</p>
<p>This multithreaded design does introduce some contention issues when accessing the data structure shared between the threads of operation. When the hook function tries to place details in the structure, it must first acquire an exclusive lock. Likewise, when the processing thread tries to read details from the structure, it must also acquire an exclusive lock to do so. If one thread holds the lock, the other must wait before it can obtain it. This does introduce some additional bounded delay into the kernel's packet processing code path.</p>
<p>In some cases (e.g., low memory, connection termination), TCP packets that enter the <code>SIFTR</code> pfil(9) hook function will not trigger a log message to be generated. <code>SIFTR</code> refers to this outcome as a &quot;skipped packet&quot;. Note that <code>SIFTR</code> always ensures that packets are allowed to continue through the stack, even if they could not successfully trigger a data log message. <code>SIFTR</code> will therefore not introduce any packet loss for TCP/IP packets traversing the network stack.</p> <h3>Important Behaviours</h3>
<p>The behaviour of a log file path change whilst the module is enabled is as follows:</p>
<ol> <li>Attempt to open the new file path for writing. If this fails, the path change will fail and the existing path will continue to be used.</li> <li>Assuming the new path is valid and opened successfully: <ul> <li>Flush all pending log messages to the old file path.</li> <li>Close the old file path.</li> <li>Switch the active log file pointer to point at the new file path.</li> <li>Commence logging to the new file.</li> </ul> </li>
</ol>
<p>During the time between the flush of pending log messages to the old file and commencing logging to the new file, new log messages will still be generated and buffered. As soon as the new file path is ready for writing, the accumulated log messages will be written out to the file.</p> <h2>EXAMPLES</h2>
<p>To enable the module's operations, run the following command as root: sysctl net.inet.siftr.enabled=1</p>
<p>To change the granularity of log messages such that 1 log message is generated for every 10 TCP packets per connection, run the following command as root: sysctl net.inet.siftr.ppl=10</p>
<p>To change the log file location to /tmp/siftr.log, run the following command as root: sysctl net.inet.siftr.logfile=/tmp/siftr.log</p> <h2>SEE ALSO</h2>
<p>tcpdump(1), tcp(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), alq(9), pfil(9)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development of this software was made possible in part by grants from the Cisco University Research Program Fund at Community Foundation Silicon Valley, and the FreeBSD Foundation.</p> <h2>HISTORY</h2>
<p><code>SIFTR</code> first appeared in FreeBSD 7.4 and FreeBSD 8.2.</p>
<p><code>SIFTR</code> was first released in 2007 by Lawrence Stewart and James Healy whilst working on the NewTCP research project at Swinburne University of Technology's Centre for Advanced Internet Architectures, Melbourne, Australia, which was made possible in part by a grant from the Cisco University Research Program Fund at Community Foundation Silicon Valley. More details are available at:</p>
<p>http://caia.swin.edu.au/urp/newtcp/</p>
<p>Work on <code>SIFTR</code> v1.2.x was sponsored by the FreeBSD Foundation as part of the &quot;Enhancing the FreeBSD TCP Implementation&quot; project 2008-2009. More details are available at:</p>
<p>http://www.freebsdfoundation.org/</p>
<p>http://caia.swin.edu.au/freebsd/etcp09/</p> <h2>AUTHORS</h2>
<p><code>SIFTR</code> was written by Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt; and James Healy &lt;<a href="mailto:jimmy@deefa.com">jimmy@deefa.com</a>&gt;.</p>
<p>This manual page was written by Lawrence Stewart &lt;<a href="mailto:lstewart@FreeBSD.org">lstewart@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Current known limitations and any relevant workarounds are outlined below:</p>
<ul> <li>The internal queue used to pass information between the threads of operation is currently unbounded. This allows <code>SIFTR</code> to cope with bursty network traffic, but sustained high packet-per-second traffic can cause exhaustion of kernel memory if the processing thread cannot keep up with the packet rate.</li> <li>If using <code>SIFTR</code> on a machine that is also running other modules utilising the pfil(9) framework e.g. dummynet(4), ipfw(8), pf(4), the order in which you load the modules is important. You should kldload the other modules first, as this will ensure TCP packets undergo any necessary manipulations before <code>SIFTR</code> &quot;sees&quot; and processes them.</li> <li>There is a known, harmless lock order reversal warning between the pfil(9) mutex and tcbinfo TCP lock reported by witness(4) when <code>SIFTR</code> is enabled in a kernel compiled with witness(4) support.</li> <li>There is no way to filter which TCP flows you wish to capture data for. Post processing is required to separate out data belonging to particular flows of interest.</li> <li>The module does not detect deletion of the log file path. New log messages will simply be lost if the log file being used by <code>SIFTR</code> is deleted whilst the module is set to use the file. Switching to a new log file using the <i>net.inet.siftr.logfile</i> variable will create the new file and allow log messages to begin being written to disk again. The new log file path must differ from the path to the deleted file.</li> <li>The hash table used within the code is sized to hold 65536 flows. This is not a hard limit, because chaining is used to handle collisions within the hash table structure. However, we suspect (based on analogies with other hash table performance data) that the hash table look up performance (and therefore the module's packet processing performance) will degrade in an exponential manner as the number of unique flows handled in a module enable/disable cycle approaches and surpasses 65536.</li> <li>There is no garbage collection performed on the flow hash table. The only way currently to flush it is to disable <code>SIFTR</code>.</li> <li>The PPL variable applies to packets that make it into the processing thread, not total packets received in the hook function. Packets are skipped before the PPL variable is applied, which means there may be a slight discrepancy in the triggering of log messages. For example, if PPL was set to 10, and the 8th packet since the last log message is skipped, the 11th packet will actually trigger the log message to be generated. This is discussed in greater depth in CAIA technical report 070824A.</li> <li>At the time of writing, there was no simple way to hook into the TCP layer to intercept packets. <code>SIFTR</code>'s use of IP layer hook points means all IP traffic will be processed by the <code>SIFTR</code> pfil(9) hook function, which introduces minor, but nonetheless unnecessary packet delay and processing overhead on the system for non-TCP packets as well. Hooking in at the IP layer is also not ideal from the data gathering point of view. Packets traversing up the stack will be intercepted and cause a log message generation BEFORE they have been processed by the TCP layer, which means we cannot observe the cause-and-affect relationship between inbound events and the corresponding TCP control block as precisely as could be. Ideally, <code>SIFTR</code> should intercept packets after they have been processed by the TCP layer i.e. intercept packets coming up the stack after they have been processed by tcp_input(), and intercept packets coming down the stack after they have been processed by tcp_output(). The current code still gives satisfactory granularity though, as inbound events tend to trigger outbound events, allowing the cause-and-effect to be observed indirectly by capturing the state on outbound events as well.</li> <li>The &quot;inflight bytes&quot; value logged by <code>SIFTR</code> does not take into account bytes that have been SACK'ed by the receiving host.</li> <li>Packet hash generation does not currently work for IPv6 based TCP packets.</li> <li>Compressed notation is not used for IPv6 address representation. This consumes more bytes than is necessary in log output.</li>
</ul>
