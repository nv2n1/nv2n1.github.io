---
title: "tcp(4)"
name: "tcp"
section: "4"
letter: "t"
url: "/docs/linux/man/4-tcp/"
description: "tcp – Internet Transmission Control Protocol"
---

<p><code>tcp</code> – Internet Transmission Control Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet/tcp.h&gt;
int
socket(AF_INET, SOCK_STREAM, 0);</code></pre><h2>DESCRIPTION</h2>
<p>The TCP protocol provides reliable, flow-controlled, two-way transmission of data. It is a byte-stream protocol used to support the <code>SOCK_STREAM</code> abstraction. TCP uses the standard Internet address format and, in addition, provides a per-host collection of “port addresses”. Thus, each address is composed of an Internet address specifying the host and network, with a specific TCP port on the host identifying the peer entity.</p>
<p>Sockets utilizing the TCP protocol are either “active” or “passive”. Active sockets initiate connections to passive sockets. By default, TCP sockets are created active; to create a passive socket, the <a href="/docs/linux/man/2-listen/">listen</a>(2) system call must be used after binding the socket with the <a href="/docs/linux/man/2-bind/">bind</a>(2) system call. Only passive sockets may use the <a href="/docs/linux/man/2-accept/">accept</a>(2) call to accept incoming connections. Only active sockets may use the <a href="/docs/linux/man/2-connect/">connect</a>(2) call to initiate connections.</p>
<p>Passive sockets may “underspecify” their location to match incoming connection requests from multiple networks. This technique, termed “wildcard addressing”, allows a single server to provide service to clients on multiple networks. To create a socket which listens on all networks, the Internet address <code>INADDR_ANY</code> must be bound. The TCP port may still be specified at this time; if the port is not specified, the system will assign one. Once a connection has been established, the socket's address is fixed by the peer entity's location. The address assigned to the socket is the address associated with the network interface through which packets are being transmitted and received. Normally, this address corresponds to the peer entity's network.</p>
<p>TCP supports a number of socket options which can be set with <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) and tested with <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2):</p>
<dl> 
<dt><code>TCP_INFO</code></dt> 
<dd>Information about a socket's underlying TCP session may be retrieved by passing the read-only option <code>TCP_INFO</code> to <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2). It accepts a single argument: a pointer to an instance of <var>struct tcp_info</var>. <p>This API is subject to change; consult the source to determine which fields are currently filled out by this option. FreeBSD specific additions include send window size, receive window size, and bandwidth-controlled window space.</p> </dd> 
<dt><code>TCP_CCALGOOPT</code></dt> 
<dd>Set or query congestion control algorithm specific parameters. See mod_cc(4) for details.</dd> 
<dt><code>TCP_CONGESTION</code></dt> 
<dd>Select or query the congestion control algorithm that TCP will use for the connection. See mod_cc(4) for details.</dd> 
<dt><code>TCP_FUNCTION_BLK</code></dt> 
<dd>Select or query the set of functions that TCP will use for this connection. This allows a user to select an alternate TCP stack. The alternate TCP stack must already be loaded in the kernel. To list the available TCP stacks, see <var>functions_available</var> in the MIB Variables section further down. To list the default TCP stack, see <var>functions_default</var> in the MIB Variables section.</dd> 
<dt><code>TCP_KEEPINIT</code></dt> 
<dd>This <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) option accepts a per-socket timeout argument of <var>u_int</var> in seconds, for new, non-established TCP connections. For the global default in milliseconds see <var>keepinit</var> in the MIB Variables section further down.</dd> 
<dt><code>TCP_KEEPIDLE</code></dt> 
<dd>This <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) option accepts an argument of <var>u_int</var> for the amount of time, in seconds, that the connection must be idle before keepalive probes (if enabled) are sent for the connection of this socket. If set on a listening socket, the value is inherited by the newly created socket upon <a href="/docs/linux/man/2-accept/">accept</a>(2). For the global default in milliseconds see <var>keepidle</var> in the MIB Variables section further down.</dd> 
<dt><code>TCP_KEEPINTVL</code></dt> 
<dd>This <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) option accepts an argument of <var>u_int</var> to set the per-socket interval, in seconds, between keepalive probes sent to a peer. If set on a listening socket, the value is inherited by the newly created socket upon <a href="/docs/linux/man/2-accept/">accept</a>(2). For the global default in milliseconds see <var>keepintvl</var> in the MIB Variables section further down.</dd> 
<dt><code>TCP_KEEPCNT</code></dt> 
<dd>This <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) option accepts an argument of <var>u_int</var> and allows a per-socket tuning of the number of probes sent, with no response, before the connection will be dropped. If set on a listening socket, the value is inherited by the newly created socket upon <a href="/docs/linux/man/2-accept/">accept</a>(2). For the global default see the <var>keepcnt</var> in the MIB Variables section further down.</dd> 
<dt><code>TCP_NODELAY</code></dt> 
<dd>Under most circumstances, TCP sends data when it is presented; when outstanding data has not yet been acknowledged, it gathers small amounts of output to be sent in a single packet once an acknowledgement is received. For a small number of clients, such as window systems that send a stream of mouse events which receive no replies, this packetization may cause significant delays. The boolean option <code>TCP_NODELAY</code> defeats this algorithm.</dd> 
<dt><code>TCP_MAXSEG</code></dt> 
<dd>By default, a sender- and receiver-TCP will negotiate among themselves to determine the maximum segment size to be used for each connection. The <code>TCP_MAXSEG</code> option allows the user to determine the result of this negotiation, and to reduce it if desired.</dd> 
<dt><code>TCP_NOOPT</code></dt> 
<dd>TCP usually sends a number of options in each packet, corresponding to various TCP extensions which are provided in this implementation. The boolean option <code>TCP_NOOPT</code> is provided to disable TCP option use on a per-connection basis.</dd> 
<dt><code>TCP_NOPUSH</code></dt> 
<dd>By convention, the sender-TCP will set the “push” bit, and begin transmission immediately (if permitted) at the end of every user call to <a href="/docs/linux/man/2-write/">write</a>(2) or <a href="/docs/linux/man/2-writev/">writev</a>(2). When this option is set to a non-zero value, TCP will delay sending any data at all until either the socket is closed, or the internal send buffer is filled.</dd> 
<dt><code>TCP_MD5SIG</code></dt> 
<dd>This option enables the use of MD5 digests (also known as TCP-MD5) on writes to the specified socket. Outgoing traffic is digested; digests on incoming traffic are verified. When this option is enabled on a socket, all inbound and outgoing TCP segments must be signed with MD5 digests. <p>One common use for this in a FreeBSD router deployment is to enable based routers to interwork with Cisco equipment at peering points. Support for this feature conforms to RFC 2385.</p> <p>In order for this option to function correctly, it is necessary for the administrator to add a tcp-md5 key entry to the system's security associations database (SADB) using the <a href="/docs/linux/man/8-setkey/">setkey</a>(8) utility. This entry can only be specified on a per-host basis at this time.</p> <p>If an SADB entry cannot be found for the destination, the system does not send any outgoing segments and drops any inbound segments.</p> <p>Each dropped segment is taken into account in the TCP protocol statistics.</p> </dd>
</dl>
<p>The option level for the <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) call is the protocol number for TCP, available from <a href="/docs/linux/man/3-getprotobyname/">getprotobyname</a>(3), or <code>IPPROTO_TCP</code>. All options are declared in <code>&lt;netinet/tcp.h&gt;</code>.</p>
<p>Options at the IP transport level may be used with TCP; see ip(4). Incoming connection requests that are source-routed are noted, and the reverse source route is used in responding.</p>
<p>The default congestion control algorithm for TCP is cc_newreno(4). Other congestion control algorithms can be made available using the mod_cc(4) framework.</p> <h3>MIB Variables</h3>
<p>The TCP protocol implements a number of variables in the <var>net.inet.tcp</var> branch of the sysctl(3) MIB.</p>
<dl> 
<dt><code>TCPCTL_DO_RFC1323</code></dt> 
<dd>(<var>rfc1323</var>) Implement the window scaling and timestamp options of RFC 1323 (default is true).</dd> 
<dt><code>TCPCTL_MSSDFLT</code></dt> 
<dd>(<var>mssdflt</var>) The default value used for the maximum segment size (“MSS”) when no advice to the contrary is received from MSS negotiation.</dd> 
<dt><code>TCPCTL_SENDSPACE</code></dt> 
<dd>(<var>sendspace</var>) Maximum TCP send window.</dd> 
<dt><code>TCPCTL_RECVSPACE</code></dt> 
<dd>(<var>recvspace</var>) Maximum TCP receive window.</dd> 
<dt><var>log_in_vain</var></dt> 
<dd>Log any connection attempts to ports where there is not a socket accepting connections. The value of 1 limits the logging to SYN (connection establishment) packets only. That of 2 results in any TCP packets to closed ports being logged. Any value unlisted above disables the logging (default is 0, i.e., the logging is disabled).</dd> 
<dt><var>msl</var></dt> 
<dd>The Maximum Segment Lifetime, in milliseconds, for a packet.</dd> 
<dt><var>keepinit</var></dt> 
<dd>Timeout, in milliseconds, for new, non-established TCP connections. The default is 75000 msec.</dd> 
<dt><var>keepidle</var></dt> 
<dd>Amount of time, in milliseconds, that the connection must be idle before keepalive probes (if enabled) are sent. The default is 7200000 msec (2 hours).</dd> 
<dt><var>keepintvl</var></dt> 
<dd>The interval, in milliseconds, between keepalive probes sent to remote machines, when no response is received on a <var>keepidle</var> probe. The default is 75000 msec.</dd> 
<dt><var>keepcnt</var></dt> 
<dd>Number of probes sent, with no response, before a connection is dropped. The default is 8 packets.</dd> 
<dt><var>always_keepalive</var></dt> 
<dd>Assume that <code>SO_KEEPALIVE</code> is set on all TCP connections, the kernel will periodically send a packet to the remote host to verify the connection is still up.</dd> 
<dt><var>icmp_may_rst</var></dt> 
<dd>Certain ICMP unreachable messages may abort connections in SYN-SENT state.</dd> 
<dt><var>do_tcpdrain</var></dt> 
<dd>Flush packets in the TCP reassembly queue if the system is low on mbufs.</dd> 
<dt><var>blackhole</var></dt> 
<dd>If enabled, disable sending of RST when a connection is attempted to a port where there is not a socket accepting connections. See blackhole(4).</dd> 
<dt><var>delayed_ack</var></dt> 
<dd>Delay ACK to try and piggyback it onto a data packet.</dd> 
<dt><var>delacktime</var></dt> 
<dd>Maximum amount of time, in milliseconds, before a delayed ACK is sent.</dd> 
<dt><var>path_mtu_discovery</var></dt> 
<dd>Enable Path MTU Discovery.</dd> 
<dt><var>tcbhashsize</var></dt> 
<dd>Size of the TCP control-block hash table (read-only). This may be tuned using the kernel option <code>TCBHASHSIZE</code> or by setting <var>net.inet.tcp.tcbhashsize</var> in the loader(8).</dd> 
<dt><var>pcbcount</var></dt> 
<dd>Number of active process control blocks (read-only).</dd> 
<dt><var>syncookies</var></dt> 
<dd>Determines whether or not SYN cookies should be generated for outbound SYN-ACK packets. SYN cookies are a great help during SYN flood attacks, and are enabled by default. (See syncookies(4).)</dd> 
<dt><var>isn_reseed_interval</var></dt> 
<dd>The interval (in seconds) specifying how often the secret data used in RFC 1948 initial sequence number calculations should be reseeded. By default, this variable is set to zero, indicating that no reseeding will occur. Reseeding should not be necessary, and will break <code>TIME_WAIT</code> recycling for a few minutes.</dd> 
<dt><var>reass.cursegments</var></dt> 
<dd>The current total number of segments present in all reassembly queues.</dd> 
<dt><var>reass.maxsegments</var></dt> 
<dd>The maximum limit on the total number of segments across all reassembly queues. The limit can be adjusted as a tunable.</dd> 
<dt><var>reass.maxqueuelen</var></dt> 
<dd>The maximum number of segments allowed in each reassembly queue. By default, the system chooses a limit based on each TCP connection's receive buffer size and maximum segment size (MSS). The actual limit applied to a session's reassembly queue will be the lower of the system-calculated automatic limit and the user-specified <var>reass.maxqueuelen</var> limit.</dd> 
<dt><var>rexmit_initial</var>, <var>rexmit_min</var>, <var>rexmit_slop</var></dt> 
<dd>Adjust the retransmit timer calculation for TCP. The slop is typically added to the raw calculation to take into account occasional variances that the SRTT (smoothed round-trip time) is unable to accommodate, while the minimum specifies an absolute minimum. While a number of TCP RFCs suggest a 1 second minimum, these RFCs tend to focus on streaming behavior, and fail to deal with the fact that a 1 second minimum has severe detrimental effects over lossy interactive connections, such as a 802.11b wireless link, and over very fast but lossy connections for those cases not covered by the fast retransmit code. For this reason, we use 200ms of slop and a near-0 minimum, which gives us an effective minimum of 200ms (similar to Linux). The initial value is used before an RTT measurement has been performed.</dd> 
<dt><var>initcwnd_segments</var></dt> 
<dd>Enable the ability to specify initial congestion window in number of segments. The default value is 10 as suggested by RFC 6928. Changing the value on fly would not affect connections using congestion window from the hostcache. Caution: This regulates the burst of packets allowed to be sent in the first RTT. The value should be relative to the link capacity. Start with small values for lower-capacity links. Large bursts can cause buffer overruns and packet drops if routers have small buffers or the link is experiencing congestion.</dd> 
<dt><var>rfc6675_pipe</var></dt> 
<dd>Calculate the bytes in flight using the algorithm described in RFC 6675, and is also a prerequisite to enable Proportional Rate Reduction.</dd> 
<dt><var>rfc3042</var></dt> 
<dd>Enable the Limited Transmit algorithm as described in RFC 3042. It helps avoid timeouts on lossy links and also when the congestion window is small, as happens on short transfers.</dd> 
<dt><var>rfc3390</var></dt> 
<dd>Enable support for RFC 3390, which allows for a variable-sized starting congestion window on new connections, depending on the maximum segment size. This helps throughput in general, but particularly affects short transfers and high-bandwidth large propagation-delay connections.</dd> 
<dt><var>sack.enable</var></dt> 
<dd>Enable support for RFC 2018, TCP Selective Acknowledgment option, which allows the receiver to inform the sender about all successfully arrived segments, allowing the sender to retransmit the missing segments only.</dd> 
<dt><var>sack.maxholes</var></dt> 
<dd>Maximum number of SACK holes per connection. Defaults to 128.</dd> 
<dt><var>sack.globalmaxholes</var></dt> 
<dd>Maximum number of SACK holes per system, across all connections. Defaults to 65536.</dd> 
<dt><var>maxtcptw</var></dt> 
<dd>When a TCP connection enters the <code>TIME_WAIT</code> state, its associated socket structure is freed, since it is of negligible size and use, and a new structure is allocated to contain a minimal amount of information necessary for sustaining a connection in this state, called the compressed TCP TIME_WAIT state. Since this structure is smaller than a socket structure, it can save a significant amount of system memory. The <var>net.inet.tcp.maxtcptw</var> MIB variable controls the maximum number of these structures allocated. By default, it is initialized to <var>kern.ipc.maxsockets</var> / 5.</dd> 
<dt><var>nolocaltimewait</var></dt> 
<dd>Suppress creating of compressed TCP TIME_WAIT states for connections in which both endpoints are local.</dd> 
<dt><var>fast_finwait2_recycle</var></dt> 
<dd>Recycle TCP <code>FIN_WAIT_2</code> connections faster when the socket is marked as <code>SBS_CANTRCVMORE</code> (no user process has the socket open, data received on the socket cannot be read). The timeout used here is <var>finwait2_timeout</var>.</dd> 
<dt><var>finwait2_timeout</var></dt> 
<dd>Timeout to use for fast recycling of TCP <code>FIN_WAIT_2</code> connections. Defaults to 60 seconds.</dd> 
<dt><var>ecn.enable</var></dt> 
<dd>Enable support for TCP Explicit Congestion Notification (ECN). ECN allows a TCP sender to reduce the transmission rate in order to avoid packet drops. Settings: <dl> 
<dt>0</dt> 
<dd>Disable ECN.</dd> 
<dt>1</dt> 
<dd>Allow incoming connections to request ECN. Outgoing connections will request ECN.</dd> 
<dt>2</dt> 
<dd>Allow incoming connections to request ECN. Outgoing connections will not request ECN.</dd> </dl> </dd> 
<dt><var>ecn.maxretries</var></dt> 
<dd>Number of retries (SYN or SYN/ACK retransmits) before disabling ECN on a specific connection. This is needed to help with connection establishment when a broken firewall is in the network path.</dd> 
<dt><var>pmtud_blackhole_detection</var></dt> 
<dd>Turn on automatic path MTU blackhole detection. In case of retransmits OS will lower the MSS to check if it's MTU problem. If current MSS is greater than configured value to try, it will be set to configured value, otherwise, MSS will be set to default values (<var>net.inet.tcp.mssdflt</var> and <var>net.inet.tcp.v6mssdflt</var>).</dd> 
<dt><var>pmtud_blackhole_mss</var></dt> 
<dd>MSS to try for IPv4 if PMTU blackhole detection is turned on.</dd> 
<dt><var>v6pmtud_blackhole_mss</var></dt> 
<dd>MSS to try for IPv6 if PMTU blackhole detection is turned on.</dd> 
<dt><var>pmtud_blackhole_activated</var></dt> 
<dd>Number of times configured values were used in an attempt to downshift.</dd> 
<dt><var>pmtud_blackhole_activated_min_mss</var></dt> 
<dd>Number of times default MSS was used in an attempt to downshift.</dd> 
<dt><var>pmtud_blackhole_failed</var></dt> 
<dd>Number of connections for which retransmits continued even after MSS downshift.</dd> 
<dt><var>functions_available</var></dt> 
<dd>List of available TCP function blocks (TCP stacks).</dd> 
<dt><var>functions_default</var></dt> 
<dd>The default TCP function block (TCP stack).</dd> 
<dt><var>functions_inherit_listen_socket_stack</var></dt> 
<dd>Determines whether to inherit listen socket's tcp stack or use the current system default tcp stack, as defined by <var>functions_default</var>. Default is true.</dd> 
<dt><var>insecure_rst</var></dt> 
<dd>Use criteria defined in RFC793 instead of RFC5961 for accepting RST segments. Default is false.</dd> 
<dt><var>insecure_syn</var></dt> 
<dd>Use criteria defined in RFC793 instead of RFC5961 for accepting SYN segments. Default is false.</dd> 
<dt><var>ts_offset_per_conn</var></dt> 
<dd>When initializing the TCP timestamps, use a per connection offset instead of a per host pair offset. Default is to use per connection offsets as recommended in RFC 7323.</dd>
</dl> <h2>ERRORS</h2>
<p>A socket operation may fail with one of the following errors returned:</p>
<dl> 
<dt>[<code>EISCONN</code>]</dt> 
<dd>when trying to establish a connection on a socket which already has one;</dd> 
<dt>[<code>ENOBUFS</code>] or [<code>ENOMEM</code>]</dt> 
<dd>when the system runs out of memory for an internal data structure;</dd> 
<dt>[<code>ETIMEDOUT</code>]</dt> 
<dd>when a connection was dropped due to excessive retransmissions;</dd> 
<dt>[<code>ECONNRESET</code>]</dt> 
<dd>when the remote peer forces the connection to be closed;</dd> 
<dt>[<code>ECONNREFUSED</code>]</dt> 
<dd>when the remote peer actively refuses connection establishment (usually because no process is listening to the port);</dd> 
<dt>[<code>EADDRINUSE</code>]</dt> 
<dd>when an attempt is made to create a socket with a port which has already been allocated;</dd> 
<dt>[<code>EADDRNOTAVAIL</code>]</dt> 
<dd>when an attempt is made to create a socket with a network address for which no network interface exists;</dd> 
<dt>[<code>EAFNOSUPPORT</code>]</dt> 
<dd>when an attempt is made to bind or connect a socket to a multicast address.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>when trying to change TCP function blocks at an invalid point in the session;</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>when trying to use a TCP function block that is not available;</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), sysctl(3), blackhole(4), inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ip(4), mod_cc(4), siftr(4), syncache(4), <a href="/docs/linux/man/8-setkey/">setkey</a>(8), tcp_functions(9)</p>
<p><cite>V. Jacobson, R. Braden, and D. Borman, TCP Extensions for High Performance, RFC 1323.</cite></p>
<p><cite>A. Heffernan, Protection of BGP Sessions via the TCP MD5 Signature Option, RFC 2385.</cite></p>
<p><cite>K. Ramakrishnan, S. Floyd, and D. Black, The Addition of Explicit Congestion Notification (ECN) to IP, RFC 3168.</cite></p> <h2>HISTORY</h2>
<p>The TCP protocol appeared in 4.2BSD. The RFC 1323 extensions for window scaling and timestamps were added in 4.4BSD. The <code>TCP_INFO</code> option was introduced in Linux 2.6 and is <i>subject to change</i>.</p>
