---
title: "dtrace_tcp(4)"
name: "dtrace_tcp"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dtrace_tcp/"
description: "dtrace_tcp – a DTrace provider for tracing events related to the tcp(4) protocol"
---

<p><code>dtrace_tcp</code> – a DTrace provider for tracing events related to the tcp(4) protocol</p> <h2>SYNOPSIS</h2>
<pre><code>tcp:::accept-established(pktinfo_t *, csinfo_t *, ipinfo_t *, tcpsinfo_t *, tcpinfo_t *);
tcp:::accept-refused(pktinfo_t *, csinfo_t *, ipinfo_t *, tcpsinfo_t *, tcpinfo_t *);
tcp:::connect-established(pktinfo_t *, csinfo_t *, ipinfo_t *, tcpsinfo_t *, tcpinfo_t *);
tcp:::connect-refused(pktinfo_t *, csinfo_t *, ipinfo_t *, tcpsinfo_t *, tcpinfo_t *);
tcp:::connect-request(pktinfo_t *, csinfo_t *, ipinfo_t *, tcpsinfo_t *, tcpinfo_t *);
tcp:::receive(pktinfo_t *, csinfo_t *, ipinfo_t *, tcpsinfo_t *, tcpinfo_t *);
tcp:::send(pktinfo_t *, csinfo_t *, ipinfo_t *, tcpsinfo_t *, tcpinfo_t *);
tcp:::state-change(void *, csinfo_t *, void *, tcpsinfo_t *, void *, tcplsinfo_t *);</code></pre><h2>DESCRIPTION</h2>
<p>The DTrace <code>tcp</code> provider allows users to trace events in the tcp(4) protocol implementation. This provider is similar to the dtrace_ip(4) and dtrace_udp(4) providers, but additionally contains probes corresponding to protocol events at a level higher than packet reception and transmission. All <code>tcp</code> probes except for <code>tcp:::state-change</code>() have the same number and type of arguments. The last three arguments are used to describe a TCP segment: the <var>ipinfo_t</var> argument exposes the version-agnostic fields of the IP header, while the <var>tcpinfo_t</var> argument exposes the TCP header, and the <var>tcpsinfo_t</var> argument describes details of the corresponding TCP connection state, if any. Their fields are described in the ARGUMENTS section.</p>
<p>The <code>tcp:::accept-established</code>() probe fires when a remotely-initiated active TCP open succeeds. At this point the new connection is in the ESTABLISHED state, and the probe arguments expose the headers associated with the final ACK of the three-way handshake. The <code>tcp:::accept-refused</code>() probe fires when a SYN arrives on a port without a listening socket. The probe arguments expose the headers associated with the RST to be transmitted to the remote host in response to the SYN segment.</p>
<p>The <code>tcp:::connect-established</code>(), <code>tcp:::connect-refused</code>(), and <code>tcp:::connect-request</code>() probes are similar to the ‘<code>accept</code>’ probes, except that they correspond to locally-initiated TCP connections. The <code>tcp:::connect-established</code>() probe fires when the SYN-ACK segment of a three-way handshake is received from the remote host and a final ACK is prepared for transmission. This occurs immediately after the local connection state transitions from SYN-SENT to ESTABLISHED. The probe arguments describe the headers associated with the received SYN-ACK segment. The <code>tcp:::connect-refused</code>() probe fires when the local host receives a RST segment in response to a SYN segment, indicating that the remote host refused to open a connection. The probe arguments describe the IP and TCP headers associated with the received RST segment. The <code>tcp:::connect-request</code>() probe fires as the kernel prepares to transmit the initial SYN segment of a three-way handshake.</p>
<p>The <code>tcp:::send</code>() and <code>tcp:::receive</code>() probes fire when the host sends or receives a TCP packet, respectively. As with the dtrace_udp(4) provider, <code>tcp</code> probes fire only for packets sent by or to the local host; forwarded packets are handled in the IP layer and are only visible to the dtrace_ip(4) provider.</p>
<p>The <code>tcp:::state-change</code>() probe fires upon local TCP connection state transitions. Its first, third and fifth arguments are currently always <code>NULL</code>. Its last argument describes the from-state in the transition, and the to-state can be obtained from <code>args[3]-&gt;tcps_state</code>.</p> <h2>ARGUMENTS</h2>
<p>The <var>pktinfo_t</var> argument is currently unimplemented and is included for compatibility with other implementations of this provider. Its fields are:</p> <dl> 
<dt><var>uinptr_t pkt_addr</var></dt> 
<dd>Always set to 0.</dd>
</dl> <p>The <var>csinfo_t</var> argument is currently unimplemented and is included for compatibility with other implementations of this provider. Its fields are:</p> <dl> 
<dt><var>uintptr_t cs_addr</var></dt> 
<dd>Always set to 0.</dd> 
<dt><var>uint64_t cs_cid</var></dt> 
<dd>A pointer to the <var>struct inpcb</var> for this packet, or <code>NULL</code>.</dd> 
<dt><var>pid_t cs_pid</var></dt> 
<dd>Always set to 0.</dd>
</dl> <p>The <var>ipinfo_t</var> type is a version-agnostic representation of fields from an IP header. Its fields are described in the dtrace_ip(4) manual page.</p>
<p>The <var>tcpsinfo_t</var> type is used to provide a stable representation of TCP connection state. Some <code>tcp</code> probes, such as <code>tcp:::accept-refused</code>(), fire in a context where there is no TCP connection; this argument is <code>NULL</code> in that case. Its fields are:</p> <dl> 
<dt><var>uintptr_t tcps_addr</var></dt> 
<dd>The address of the corresponding TCP control block. This is currently a pointer to a <var>struct tcpcb</var>.</dd> 
<dt><var>int tcps_local</var></dt> 
<dd>A boolean indicating whether the connection is local to the host. Currently unimplemented and always set to -1.</dd> 
<dt><var>int tcps_active</var></dt> 
<dd>A boolean indicating whether the connection was initiated by the local host. Currently unimplemented and always set to -1.</dd> 
<dt><var>uint16_t tcps_lport</var></dt> 
<dd>Local TCP port.</dd> 
<dt><var>uint16_t tcps_rport</var></dt> 
<dd>Remote TCP port.</dd> 
<dt><var>string tcps_laddr</var></dt> 
<dd>Local address.</dd> 
<dt><var>string tcps_raddr</var></dt> 
<dd>Remote address.</dd> 
<dt><var>int32_t tcps_state</var></dt> 
<dd>Current TCP state. The valid TCP state values are given by the constants prefixed with ‘<code>TCPS_</code>’ in /usr/lib/dtrace/tcp.d.</dd> 
<dt><var>uint32_t tcps_iss</var></dt> 
<dd>Initial send sequence number.</dd> 
<dt><var>uint32_t tcps_suna</var></dt> 
<dd>Initial sequence number of sent but unacknowledged data.</dd> 
<dt><var>uint32_t tcps_snxt</var></dt> 
<dd>Next sequence number for send.</dd> 
<dt><var>uint32_t tcps_rack</var></dt> 
<dd>Sequence number of received and acknowledged data.</dd> 
<dt><var>uint32_t tcps_rnxt</var></dt> 
<dd>Next expected sequence number for receive.</dd> 
<dt><var>u_long tcps_swnd</var></dt> 
<dd>TCP send window size.</dd> 
<dt><var>int32_t tcps_snd_ws</var></dt> 
<dd>Window scaling factor for the TCP send window.</dd> 
<dt><var>u_long tcps_rwnd</var></dt> 
<dd>TCP receive window size.</dd> 
<dt><var>int32_t tcps_rcv_ws</var></dt> 
<dd>Window scaling factor for the TCP receive window.</dd> 
<dt><var>u_long tcps_cwnd</var></dt> 
<dd>TCP congestion window size.</dd> 
<dt><var>u_long tcps_cwnd_ssthresh</var></dt> 
<dd>Congestion window threshold at which slow start ends and congestion avoidance begins.</dd> 
<dt><var>uint32_t tcps_sack_fack</var></dt> 
<dd>Last sequence number selectively acknowledged by the receiver.</dd> 
<dt><var>uint32_t tcps_sack_snxt</var></dt> 
<dd>Next selectively acknowledge sequence number at which to begin retransmitting.</dd> 
<dt><var>uint32_t tcps_rto</var></dt> 
<dd>Round-trip timeout, in milliseconds.</dd> 
<dt><var>uint32_t tcps_mss</var></dt> 
<dd>Maximum segment size.</dd> 
<dt><var>int tcps_retransmit</var></dt> 
<dd>A boolean indicating that the local sender is retransmitting data.</dd> 
<dt><var>int tcps_srtt</var></dt> 
<dd>Smoothed round-trip time.</dd>
</dl> <p>The <var>tcpinfo_t</var> type exposes the fields in a TCP segment header in host order. Its fields are:</p> <dl> 
<dt><var>uint16_t tcp_sport</var></dt> 
<dd>Source TCP port.</dd> 
<dt><var>uint16_t tcp_dport</var></dt> 
<dd>Destination TCP port.</dd> 
<dt><var>uint32_t tcp_seq</var></dt> 
<dd>Sequence number.</dd> 
<dt><var>uint32_t tcp_ack</var></dt> 
<dd>Acknowledgement number.</dd> 
<dt><var>uint8_t tcp_offset</var></dt> 
<dd>Data offset, in bytes.</dd> 
<dt><var>uint8_t tcp_flags</var></dt> 
<dd>TCP flags.</dd> 
<dt><var>uint16_t tcp_window</var></dt> 
<dd>TCP window size.</dd> 
<dt><var>uint16_t tcp_checksum</var></dt> 
<dd>Checksum.</dd> 
<dt><var>uint16_t tcp_urgent</var></dt> 
<dd>Urgent data pointer.</dd> 
<dt><var>struct tcphdr *tcp_hdr</var></dt> 
<dd>A pointer to the raw TCP header.</dd>
</dl> <p>The <var>tcplsinfo_t</var> type is used by the <code>tcp:::state-change</code>() probe to provide the from-state of a transition. Its fields are:</p> <dl> 
<dt><var>int32_t tcps_state</var></dt> 
<dd>A TCP state. The valid TCP state values are given by the constants prefixed with ‘<code>TCPS_</code>’ in /usr/lib/dtrace/tcp.d.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/lib/dtrace/tcp.d</dt> 
<dd>DTrace type and translator definitions for the <code>tcp</code> provider.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following script logs TCP segments in real time:</p> <pre>#pragma D option quiet
#pragma D option switchrate=10hz

dtrace:::BEGIN
{
        printf(&quot; %3s %15s:%-5s      %15s:%-5s %6s  %s\n&quot;, &quot;CPU&quot;,
            &quot;LADDR&quot;, &quot;LPORT&quot;, &quot;RADDR&quot;, &quot;RPORT&quot;, &quot;BYTES&quot;, &quot;FLAGS&quot;);
}

tcp:::send
{
        this-&gt;length = args[2]-&gt;ip_plength - args[4]-&gt;tcp_offset;
        printf(&quot; %3d %16s:%-5d -&gt; %16s:%-5d %6d  (&quot;, cpu, args[2]-&gt;ip_saddr,
            args[4]-&gt;tcp_sport, args[2]-&gt;ip_daddr, args[4]-&gt;tcp_dport,
            this-&gt;length);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_FIN ? &quot;FIN|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_SYN ? &quot;SYN|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_RST ? &quot;RST|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_PUSH ? &quot;PUSH|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_ACK ? &quot;ACK|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_URG ? &quot;URG|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags == 0 ? &quot;null &quot; : &quot;&quot;);
        printf(&quot;;
}

tcp:::receive
{
        this-&gt;length = args[2]-&gt;ip_plength - args[4]-&gt;tcp_offset;
        printf(&quot; %3d %16s:%-5d &lt;- %16s:%-5d %6d  (&quot;, cpu,
            args[2]-&gt;ip_daddr, args[4]-&gt;tcp_dport, args[2]-&gt;ip_saddr,
            args[4]-&gt;tcp_sport, this-&gt;length);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_FIN ? &quot;FIN|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_SYN ? &quot;SYN|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_RST ? &quot;RST|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_PUSH ? &quot;PUSH|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_ACK ? &quot;ACK|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags &amp; TH_URG ? &quot;URG|&quot; : &quot;&quot;);
        printf(&quot;%s&quot;, args[4]-&gt;tcp_flags == 0 ? &quot;null &quot; : &quot;&quot;);
        printf(&quot;;
}</pre><p>The following script logs TCP connection state changes as they occur:</p><pre>#pragma D option quiet
#pragma D option switchrate=25hz

int last[int];

dtrace:::BEGIN
{
        printf(&quot;   %12s %-20s    %-20s %s\n&quot;,
            &quot;DELTA(us)&quot;, &quot;OLD&quot;, &quot;NEW&quot;, &quot;TIMESTAMP&quot;);
}

tcp:::state-change
{
        this-&gt;elapsed = (timestamp - last[args[1]-&gt;cs_cid]) / 1000;
        printf(&quot;   %12d %-20s -&gt; %-20s %d\n&quot;, this-&gt;elapsed,
            tcp_state_string[args[5]-&gt;tcps_state],
            tcp_state_string[args[3]-&gt;tcps_state], timestamp);
        last[args[1]-&gt;cs_cid] = timestamp;
}

tcp:::state-change
/last[args[1]-&gt;cs_cid] == 0/
{
        printf(&quot;   %12s %-20s -&gt; %-20s %d\n&quot;, &quot;-&quot;,
            tcp_state_string[args[5]-&gt;tcps_state],
            tcp_state_string[args[3]-&gt;tcps_state], timestamp);
        last[args[1]-&gt;cs_cid] = timestamp;
}</pre> <h2>COMPATIBILITY</h2>
<p>This provider is compatible with the <code>tcp</code> provider in Solaris.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), dtrace_ip(4), dtrace_sctp(4), dtrace_udp(4), dtrace_udplite(4), tcp(4), SDT(9)</p> <h2>HISTORY</h2>
<p>The <code>tcp</code> provider first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Mark Johnston &lt;<a href="mailto:markj@FreeBSD.org">markj@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <var>tcps_local</var> and <var>tcps_active</var> fields of <var>tcpsinfo_t</var> are not filled in by the translator.</p>
