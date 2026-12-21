---
title: "ss(8)"
name: "ss"
section: "8"
letter: "s"
url: "/docs/linux/man/8-ss/"
description: "ss – another utility to investigate sockets"
---

<p>ss – another utility to investigate sockets</p> <h2>SYNOPSIS</h2>
<pre><code>ss [options] [ FILTER ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ss</b> is used to dump socket statistics. It allows showing information similar to <i>netstat</i>. It can display more TCP and state information than other tools.</p>
 <h2>OPTIONS</h2>
<p>When no option is used ss displays a list of open non-listening sockets (e.g. TCP/UNIX/UDP) that have established connections.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Output version information.</dd> 
<dt><b>-H, --no-header</b></dt> 
<dd>Suppress header line.</dd> 
<dt><b>-Q, --no-queues</b></dt> 
<dd>Suppress sending and receiving queue columns.</dd> 
<dt><b>-O, --oneline</b></dt> 
<dd>Print each socket's data on a single line.</dd> 
<dt><b>-n, --numeric</b></dt> 
<dd>Do not try to resolve service names. Show exact bandwidth values, instead of human-readable values.</dd> 
<dt><b>-r, --resolve</b></dt> 
<dd>Try to resolve numeric address/ports.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Display both listening and non-listening (for TCP this means established connections) sockets.</dd> 
<dt><b>-l, --listening</b></dt> 
<dd>Display only listening sockets (these are omitted by default).</dd> 
<dt><b>-B, --bound-inactive</b></dt> 
<dd>Display only TCP bound but inactive (not listening, connecting, etc.) sockets (these are omitted by default).</dd> 
<dt><b>-o, --options</b></dt> 
<dd>Show timer information. For TCP protocol, the output format is:</dd>
</dl> <p>timer:(&lt;timer_name&gt;,&lt;expire_time&gt;,&lt;retrans&gt;)</p>
<dl> 
<dt><b>&lt;timer_name&gt;</b></dt> 
<dd>the name of the timer, there are five kinds of timer names:</dd>
</dl> <p><b>on</b> : means one of these timers: TCP retrans timer, TCP early retrans timer and tail loss probe timer</p>
<p><b>keepalive</b>: tcp keep alive timer</p>
<p><b>timewait</b>: timewait stage timer</p>
<p><b>persist</b>: zero window probe timer</p>
<p><b>unknown</b>: none of the above timers</p> <dl> 
<dt><b>&lt;expire_time&gt;</b></dt> 
<dd>how long until the timer will expire</dd> 
<dt><b>&lt;retrans&gt;</b></dt> 
<dd>how many times retransmissions have occurred</dd>
</dl> <dl> 
<dt><b>-e, --extended</b></dt> 
<dd>Show detailed socket information. The output format is:</dd>
</dl> <p>uid:&lt;uid_number&gt; ino:&lt;inode_number&gt; sk:&lt;cookie&gt;</p>
<dl> 
<dt><b>&lt;uid_number&gt;</b></dt> 
<dd>the user id the socket belongs to</dd> 
<dt><b>&lt;inode_number&gt;</b></dt> 
<dd>the socket's inode number in VFS</dd> 
<dt><b>&lt;cookie&gt;</b></dt> 
<dd>a uuid of the socket</dd>
</dl> <dl> 
<dt><b>-m, --memory</b></dt> 
<dd>Show socket memory usage. The output format is:</dd>
</dl> <p>skmem:(r&lt;rmem_alloc&gt;,rb&lt;rcv_buf&gt;,t&lt;wmem_alloc&gt;,tb&lt;snd_buf&gt;, <br/>
</p> <p>f&lt;fwd_alloc&gt;,w&lt;wmem_queued&gt;,o&lt;opt_mem&gt;,</p>

<p>bl&lt;back_log&gt;,d&lt;sock_drop&gt;)</p> <dl> 
<dt><b>&lt;rmem_alloc&gt;</b></dt> 
<dd>the memory allocated for receiving packets</dd> 
<dt><b>&lt;rcv_buf&gt;</b></dt> 
<dd>the total memory that can be allocated for receiving packets</dd> 
<dt><b>&lt;wmem_alloc&gt;</b></dt> 
<dd>the memory used for sending packets (which has been sent to layer 3)</dd> 
<dt><b>&lt;snd_buf&gt;</b></dt> 
<dd>the total memory that can be allocated for sending packets</dd> 
<dt><b>&lt;fwd_alloc&gt;</b></dt> 
<dd>the memory allocated by the socket as cache, but not used for receiving/sending packets yet. If memory is needed to send/receive packets, the memory in this cache will be used before allocating additional memory.</dd> 
<dt><b>&lt;wmem_queued&gt;</b></dt> 
<dd>The memory allocated for sending packets (which has not been sent to layer 3)</dd> 
<dt><b>&lt;opt_mem&gt;</b></dt> 
<dd>The memory used for storing socket options, e.g., the key for TCP MD5 signature</dd> 
<dt><b>&lt;back_log&gt;</b></dt> 
<dd>The memory used for the sk backlog queue. On a process context, if the process is receiving packets, and a new packet is received, it will be put into the sk backlog queue, so it can be received by the process immediately.</dd> 
<dt><b>&lt;sock_drop&gt;</b></dt> 
<dd>the number of packets dropped before they are de-multiplexed into the socket</dd>
</dl> <dl> 
<dt><b>-p, --processes</b></dt> 
<dd>Show processes using sockets.</dd> 
<dt><b>-T, --threads</b></dt> 
<dd>Show threads using sockets. Implies <b>-p</b>.</dd> 
<dt><b>-i, --info</b></dt> 
<dd>Show internal TCP information. Below fields may appear:</dd>
</dl> <dl> 
<dt><b>ts</b></dt> 
<dd>show string &quot;ts&quot; if the timestamp option is set</dd> 
<dt><b>sack</b></dt> 
<dd>show string &quot;sack&quot; if the sack option is set</dd> 
<dt><b>ecn</b></dt> 
<dd>show string &quot;ecn&quot; if the explicit congestion notification option is set</dd> 
<dt><b>ecnseen</b></dt> 
<dd>show string &quot;ecnseen&quot; if the saw ecn flag is found in received packets</dd> 
<dt><b>fastopen</b></dt> 
<dd>show string &quot;fastopen&quot; if the fastopen option is set</dd> 
<dt><b>cong_alg</b></dt> 
<dd>the congestion algorithm name, the default congestion algorithm is &quot;cubic&quot;</dd> 
<dt><b>wscale:&lt;snd_wscale&gt;:&lt;rcv_wscale&gt;</b></dt> 
<dd>if window scale option is used, this field shows the send scale factor and receive scale factor</dd> 
<dt><b>rto:&lt;icsk_rto&gt;</b></dt> 
<dd>tcp re-transmission timeout value, the unit is millisecond</dd> 
<dt><b>backoff:&lt;icsk_backoff&gt;</b></dt> 
<dd>used for exponential backoff re-transmission, the actual re-transmission timeout value is icsk_rto &lt;&lt; icsk_backoff</dd> 
<dt><b>rtt:&lt;rtt&gt;/&lt;rttvar&gt;</b></dt> 
<dd>rtt is the average round trip time, rttvar is the mean deviation of rtt, their units are millisecond</dd> 
<dt><b>ato:&lt;ato&gt;</b></dt> 
<dd>ack timeout, unit is millisecond, used for delay ack mode</dd> 
<dt><b>mss:&lt;mss&gt;</b></dt> 
<dd>max segment size</dd> 
<dt><b>cwnd:&lt;cwnd&gt;</b></dt> 
<dd>congestion window size</dd> 
<dt><b>pmtu:&lt;pmtu&gt;</b></dt> 
<dd>path MTU value</dd> 
<dt><b>ssthresh:&lt;ssthresh&gt;</b></dt> 
<dd>tcp congestion window slow start threshold</dd> 
<dt><b>bytes_acked:&lt;bytes_acked&gt;</b></dt> 
<dd>bytes acked</dd> 
<dt><b>bytes_received:&lt;bytes_received&gt;</b></dt> 
<dd>bytes received</dd> 
<dt><b>segs_out:&lt;segs_out&gt;</b></dt> 
<dd>segments sent out</dd> 
<dt><b>segs_in:&lt;segs_in&gt;</b></dt> 
<dd>segments received</dd> 
<dt><b>send &lt;send_bps&gt;bps</b></dt> 
<dd>egress bps</dd> 
<dt><b>lastsnd:&lt;lastsnd&gt;</b></dt> 
<dd>how long it has been since the last packet sent, the unit is millisecond</dd> 
<dt><b>lastrcv:&lt;lastrcv&gt;</b></dt> 
<dd>how long it has been since the last packet received, the unit is millisecond</dd> 
<dt><b>lastack:&lt;lastack&gt;</b></dt> 
<dd>how long it has been since the last ack received, the unit is millisecond</dd> 
<dt><b>pacing_rate &lt;pacing_rate&gt;bps/&lt;max_pacing_rate&gt;bps</b></dt> 
<dd>the pacing rate and max pacing rate</dd> 
<dt><b>rcv_space:&lt;rcv_space&gt;</b></dt> 
<dd>a helper variable for TCP internal auto tuning socket receive buffer</dd> 
<dt><b>tcp-ulp-mptcp flags:[MmBbJjecv] token:&lt;rem_token(rem_id)/loc_token(loc_id)&gt; seq:&lt;sn&gt; sfseq:&lt;ssn&gt; ssnoff:&lt;off&gt; maplen:&lt;maplen&gt;</b></dt> 
<dd>MPTCP subflow information</dd>
</dl> <dl> 
<dt><b>--tos</b></dt> 
<dd>Show ToS and priority information. Below fields may appear:</dd>
</dl> <dl> 
<dt><b>tos</b></dt> 
<dd>IPv4 Type-of-Service byte</dd> 
<dt><b>tclass</b></dt> 
<dd>IPv6 Traffic Class byte</dd> 
<dt><b>class_id</b></dt> 
<dd>Class id set by net_cls cgroup. If class is zero this shows priority set by SO_PRIORITY.</dd>
</dl> <dl> 
<dt><b>--cgroup</b></dt> 
<dd>Show cgroup information. Below fields may appear:</dd>
</dl> <dl> 
<dt><b>cgroup</b></dt> 
<dd>Cgroup v2 pathname. This pathname is relative to the mount point of the hierarchy.</dd>
</dl> <dl> 
<dt><b>--tipcinfo</b></dt> 
<dd>Show internal tipc socket information.</dd> 
<dt><b>-K, --kill</b></dt> 
<dd>Attempts to forcibly close sockets. This option displays sockets that are successfully closed and silently skips sockets that the kernel does not support closing. It supports IPv4 and IPv6 sockets only.</dd> 
<dt><b>-s, --summary</b></dt> 
<dd>Print summary statistics. This option does not parse socket lists obtaining summary from various sources. It is useful when amount of sockets is so huge that parsing /proc/net/tcp is painful.</dd> 
<dt><b>-E, --events</b></dt> 
<dd>Continually display sockets as they are destroyed</dd> 
<dt><b>-Z, --context</b></dt> 
<dd>As the <b>-p</b> option but also shows process security context. If the <b>-T</b> option is used, also shows thread security context. <p>For <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7) sockets the initiating process context is displayed as follows:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>If valid pid show the process context.</dd> 
<dt>2.</dt> 
<dd>If destination is kernel (pid = 0) show kernel initial context.</dd> 
<dt>3.</dt> 
<dd>If a unique identifier has been allocated by the kernel or netlink user, show context as &quot;unavailable&quot;. This will generally indicate that a process has more than one netlink socket active.</dd>
</dl> <dl> 
<dt><b>-z, --contexts</b></dt> 
<dd>As the <b>-Z</b> option but also shows the socket context. The socket context is taken from the associated inode and is not the actual socket context held by the kernel. Sockets are typically labeled with the context of the creating process, however the context shown will reflect any policy role, type and/or range transition rules applied, and is therefore a useful reference.</dd> 
<dt><b>-N NSNAME, --net=NSNAME</b></dt> 
<dd>Switch to the specified network namespace name.</dd> 
<dt><b>-b, --bpf</b></dt> 
<dd>Show socket classic BPF filters (only administrators are allowed to get this information).</dd> 
<dt><b>-4, --ipv4</b></dt> 
<dd>Display only IP version 4 sockets (alias for -f inet).</dd> 
<dt><b>-6, --ipv6</b></dt> 
<dd>Display only IP version 6 sockets (alias for -f inet6).</dd> 
<dt><b>-0, --packet</b></dt> 
<dd>Display PACKET sockets (alias for -f link).</dd> 
<dt><b>-t, --tcp</b></dt> 
<dd>Display TCP sockets.</dd> 
<dt><b>-u, --udp</b></dt> 
<dd>Display UDP sockets.</dd> 
<dt><b>-d, --dccp</b></dt> 
<dd>Display DCCP sockets.</dd> 
<dt><b>-w, --raw</b></dt> 
<dd>Display RAW sockets.</dd> 
<dt><b>-x, --unix</b></dt> 
<dd>Display Unix domain sockets (alias for -f unix).</dd> 
<dt><b>-S, --sctp</b></dt> 
<dd>Display SCTP sockets.</dd> 
<dt><b>--tipc</b></dt> 
<dd>Display tipc sockets (alias for -f tipc).</dd> 
<dt><b>--vsock</b></dt> 
<dd>Display vsock sockets (alias for -f vsock).</dd> 
<dt><b>--xdp</b></dt> 
<dd>Display XDP sockets (alias for -f xdp).</dd> 
<dt><b>-M, --mptcp</b></dt> 
<dd>Display MPTCP sockets.</dd> 
<dt><b>--inet-sockopt</b></dt> 
<dd>Display inet socket options.</dd> 
<dt><b>-f FAMILY, --family=FAMILY</b></dt> 
<dd>Display sockets of type FAMILY. Currently the following families are supported: unix, inet, inet6, link, netlink, vsock, tipc, xdp.</dd> 
<dt><b>-A QUERY, --query=QUERY, --socket=QUERY</b></dt> 
<dd>List of socket tables to dump, separated by commas. The following identifiers are understood: all, inet, tcp, udp, raw, unix, packet, netlink, unix_dgram, unix_stream, unix_seqpacket, packet_raw, packet_dgram, dccp, sctp, tipc, vsock_stream, vsock_dgram, xdp, mptcp. Any item in the list may optionally be prefixed by an exclamation mark (<b>!</b>) to exclude that socket table from being dumped.</dd> 
<dt><b>-D FILE, --diag=FILE</b></dt> 
<dd>Do not display anything, just dump raw information about TCP sockets to FILE after applying filters. If FILE is - stdout is used.</dd> 
<dt><b>-F FILE, --filter=FILE</b></dt> 
<dd>Read filter information from FILE. Each line of FILE is interpreted like single command line option. If FILE is - stdin is used.</dd> 
<dt><b>--bpf-maps</b></dt> 
<dd>Pretty-print all the BPF socket-local data entries for each socket.</dd> 
<dt><b>--bpf-map-id=MAP_ID</b></dt> 
<dd>Pretty-print the BPF socket-local data entries for the requested map ID. Can be used more than once.</dd> 
<dt><b>FILTER := [ state STATE-FILTER ] [ EXPRESSION ]</b></dt> 
<dd>Please take a look at the official documentation for details regarding filters.  </dd>
</dl> <h2>STATE-FILTER</h2>
<p><b>STATE-FILTER</b> allows one to construct an arbitrary set of states to match. Its syntax is sequence of keywords state and exclude followed by identifier of state.</p>
<dl> 
<dt>Available identifiers are:</dt> 
<dd> <p>All standard TCP states: <b>established</b>, <b>syn-sent</b>, <b>syn-recv</b>, <b>fin-wait-1</b>, <b>fin-wait-2</b>, <b>time-wait</b>, <b>closed</b>, <b>close-wait</b>, <b>last-ack</b>, <b>listening</b> and <b>closing.</b></p> <p><b>all</b> - for all the states</p> <p><b>connected</b> - all the states except for <b>listening</b> and <b>closed</b></p> <p><b>synchronized</b> - all the <b>connected</b> states except for <b>syn-sent</b></p> <p><b>bucket</b> - states, which are maintained as minisockets, i.e. <b>time-wait</b> and <b>syn-recv</b></p> <p><b>big</b> - opposite to <b>bucket</b></p> <p><b>bound-inactive</b> - bound but otherwise inactive sockets (not listening, connecting, etc.)</p>  </dd>
</dl> <h2>EXPRESSION</h2>
<p><b>EXPRESSION</b> allows filtering based on specific criteria. <b>EXPRESSION</b> consists of a series of predicates combined by boolean operators. The possible operators in increasing order of precedence are <b>or</b> (or | or ||), <b>and</b> (or &amp; or &amp;&amp;), and <b>not</b> (or !). If no operator is between consecutive predicates, an implicit <b>and</b> operator is assumed. Subexpressions can be grouped with &quot;(&quot; and &quot;)&quot;.</p>
<p>The following predicates are supported:</p>

<dl> 
<dt><b>{dst|src} [=] HOST</b></dt> 
<dd>Test if the destination or source matches HOST. See HOST SYNTAX for details.</dd> 
<dt><b>{dport|sport} [OP] [FAMILY:]:PORT</b></dt> 
<dd>Compare the destination or source port to PORT. OP can be any of &quot;&lt;&quot;, &quot;&lt;=&quot;, &quot;=&quot;, &quot;!=&quot;, &quot;&gt;=&quot; and &quot;&gt;&quot;, following normal arithmetic rules. FAMILY and PORT are as described in HOST SYNTAX below.</dd> 
<dt><b>dev [=|!=] DEVICE</b></dt> 
<dd>Match based on the device the connection uses. DEVICE can either be a device name or the index of the interface.</dd> 
<dt><b>fwmark [=|!=] MASK</b></dt> 
<dd>Matches based on the fwmark value for the connection. This can either be a specific mark value or a mark value followed by a &quot;/&quot; and a bitmask of which bits to use in the comparison. For example &quot;fwmark = 0x01/0x03&quot; would match if the two least significant bits of the fwmark were 0x01.</dd> 
<dt><b>cgroup [=|!=] PATH</b></dt> 
<dd>Match if the connection is part of a cgroup at the given path.</dd> 
<dt><b>autobound</b></dt> 
<dd>Match if the port or path of the source address was automatically allocated (rather than explicitly specified).</dd>
</dl>
<p>Most operators have aliases. If no operator is supplied &quot;=&quot; is assumed. Each of the following groups of operators are all equivalent:</p> <ul> <li>= == eq</li> <li>!= ne neq</li> <li>&gt; gt</li> <li>&lt; lt</li> <li>&gt;= ge geq</li> <li>&lt;= le leq</li> <li>! not</li> <li>| || or</li> <li>&amp; &amp;&amp; and</li>
</ul> <h2>HOST SYNTAX</h2>
<p>The general host syntax is [FAMILY:]ADDRESS[:PORT].</p>
<p>FAMILY must be one of the families supported by the -f option. If not given it defaults to the family given with the -f option, and if that is also missing, will assume either inet or inet6. Note that all host conditions in the expression should either all be the same family or be only inet and inet6. If there is some other mixture of families, the results will probably be unexpected.</p>
<p>The form of ADDRESS and PORT depends on the family used. &quot;*&quot; can be used as a wildcard for either the address or port. The details for each family are as follows:</p>
<dl> 
<dt><b>unix</b></dt> 
<dd>ADDRESS is a glob pattern (see <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3)) that will be matched case-insensitively against the unix socket's address. Both path and abstract names are supported. Unix addresses do not support a port, and &quot;*&quot; cannot be used as a wildcard.</dd> 
<dt><b>link</b></dt> 
<dd>ADDRESS is the case-insensitive name of an Ethernet protocol to match. PORT is either a device name or a device index for the desired link device, as seen in the output of ip link.</dd> 
<dt><b>netlink</b></dt> 
<dd>ADDRESS is a descriptor of the netlink family. Possible values come from /etc/iproute2/nl_protos. PORT is the port id of the socket, which is usually the same as the owning process id. The value &quot;kernel&quot; can be used to represent the kernel (port id of 0).</dd> 
<dt><b>vsock</b></dt> 
<dd>ADDRESS is an integer representing the CID address, and PORT is the port.</dd> 
<dt><b>inet</b> and <b>inet6</b></dt> 
<dd>ADDRESS is an ip address (either v4 or v6 depending on the family) or a DNS hostname that resolves to an ip address of the required version. An ipv6 address must be enclosed in &quot;[&quot; and &quot;]&quot; to disambiguate the port separator. The address may additionally have a prefix length given in CIDR notation (a slash followed by the prefix length in bits). PORT is either the numerical socket port, or the service name for the port to match.  </dd>
</dl> <h2>USAGE EXAMPLES</h2>
<dl> 
<dt><b>ss -t -a</b></dt> 
<dd>Display all TCP sockets.</dd> 
<dt><b>ss -t -a -Z</b></dt> 
<dd>Display all TCP sockets with process SELinux security contexts.</dd> 
<dt><b>ss -u -a</b></dt> 
<dd>Display all UDP sockets.</dd> 
<dt><b>ss -o state established '( dport = :ssh or sport = :ssh )'</b></dt> 
<dd>Display all established ssh connections.</dd> 
<dt><b>ss -x src /tmp/.X11-unix/*</b></dt> 
<dd>Find all local processes connected to X server.</dd> 
<dt><b>ss -o state fin-wait-1 '( sport = :http or sport = :https )' dst 193.233.7/24</b></dt> 
<dd>List all the tcp sockets in state FIN-WAIT-1 for our apache to network 193.233.7/24 and look at their timers.</dd> 
<dt><b>ss -a -A 'all,!tcp'</b></dt> 
<dd>List sockets in all states from all socket tables but TCP.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <br/> <b>RFC</b> 793 - https://tools.ietf.org/rfc/rfc793.txt (TCP states)</p>
 <h2>AUTHOR</h2>
<p><i>ss</i> was written by Alexey Kuznetsov, &lt;kuznet@ms2.inr.ac.ru&gt;.</p>
<p>This manual page was written by Michael Prokop &lt;mika@grml.org&gt; for the Debian project (but may be used by others).</p>
