---
title: "dtrace_sctp(4)"
name: "dtrace_sctp"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dtrace_sctp/"
description: "dtrace_sctp – a DTrace provider for tracing events related to the sctp(4) protocol"
---

<p><code>dtrace_sctp</code> – a DTrace provider for tracing events related to the sctp(4) protocol</p> <h2>SYNOPSIS</h2>
<pre><code>sctp:cwnd::init(uint32_t, uint32_t, uintptr_t, int, int);
sctp:cwnd::ack(uint32_t, uint32_t, uintptr_t, int, int);
sctp:cwnd::rttvar(uint64_t, uint64_t, uint64_t, uint64_t, uint64_t);
sctp:cwnd::rttstep(uint64_t, uint64_t, uint64_t, uint64_t, uint64_t);
sctp:cwnd::fr(uint32_t, uint32_t, uintptr_t, int, int);
sctp:cwnd::to(uint32_t, uint32_t, uintptr_t, int, int);
sctp:cwnd::bl(uint32_t, uint32_t, uintptr_t, int, int);
sctp:cwnd::ecn(uint32_t, uint32_t, uintptr_t, int, int);
sctp:cwnd::pd(uint32_t, uint32_t, uintptr_t, int, int);
sctp:rwnd:assoc:val(uint32_t, uint32_t, int, int);
sctp:flightsize:net:val(uint32_t, uint32_t, uintptr_t, int, int);
sctp:flightsize:assoc:val(uint32_t, uint32_t, int, int);
sctp:::receive(pktinfo_t *, csinfo_t *, ipinfo_t *, sctpsinfo_t *, sctpinfo_t *);
sctp:::send(pktinfo_t *, csinfo_t *, ipinfo_t *, sctpsinfo_t *, sctpinfo_t *);
sctp:::state-change(void *, csinfo_t *, void *, sctpsinfo_t *, void *, sctplsinfo_t *);</code></pre><h2>DESCRIPTION</h2>
<p>The DTrace <code>sctp</code> provider allows users to trace events in the sctp(4) protocol implementation. This provider is similar to the dtrace_ip(4) and dtrace_udp(4) providers, but additionally contains probes corresponding to protocol events at a level higher than packet reception and transmission.</p>
<p>The <code>sctp:cwnd::</code>() probes track changes in the congestion window on a netp. The <code>sctp:rwnd::</code>() probes track changes in the receiver window for an assoc. The <code>sctp:flightsize:net:val</code>() probe tracks changes in the flight size on a net or assoc and the <code>sctp:flightsize:assoc:val</code>() probe provides the total flight version.</p>
<p>The arguments of all <code>sctp</code> probes except for <code>sctp:cwnd::rtt*</code>() and <code>sctp::assoc:val</code>() are the Vtag for this end, the port number of the local side, the pointer to <code>struct sctp_nets *changing</code>, the old value of the cwnd, and the new value of the cwnd.</p>
<p>The arguments of <code>sctp:::val</code>() are similar to the above except the fourth argument is the up/down amount.</p>
<p>The <code>sctp:cwnd::rtt*</code>() probe arguments are a bitmap of <code>Vtag &lt;&lt; 32</code> | <code>localport &lt;&lt; 16</code> | <code>remoteport</code>, a bitmap of <code>obw</code> | <code>nbw</code>, a bitmap of <code>bwrtt</code> | <code>newrtt</code>, <code>flight</code>, and a bitmap of <code>(cwnd &lt;&lt; 32)</code> | <code>point &lt;&lt; 16</code> | <code>retval(0/1)</code>.</p>
<p>The <code>sctp:cwnd::init</code>() probe fires when a remotely-initiated active SCTP open succeeds. At this point the new connection is in the ESTABLISHED state, and the probe arguments expose the headers associated with the final ACK of the four-way handshake.</p>
<p>The <code>sctp:::send</code>() and <code>sctp:::receive</code>() probes fire when the host sends or receives an SCTP packet, respectively. As with the dtrace_udp(4) provider, <code>sctp</code> probes fire only for packets sent by or to the local host; forwarded packets are handled in the IP layer and are only visible to the dtrace_ip(4) provider.</p>
<p>The <code>sctp:::state-change</code>() probe fires upon local SCTP association state transitions. Its first, third and fifth arguments are currently always <code>NULL</code>. Its last argument describes the from-state in the transition, and the to-state can be obtained from <code>args[3]-&gt;sctps_state</code>.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/lib/dtrace/sctp.d</dt> 
<dd>DTrace type and translator definitions for the <code>sctp</code> provider.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A script that logs SCTP packets in real time:</p> <pre>#pragma D option quiet
#pragma D option switchrate=10hz

dtrace:::BEGIN
{
        printf(&quot; %3s %15s:%-5s      %15s:%-5s0, &quot;CPU&quot;,
            &quot;LADDR&quot;, &quot;LPORT&quot;, &quot;RADDR&quot;, &quot;RPORT&quot;);
}

sctp:::send
{
        printf(&quot; %3d %16s:%-5d -&gt; %16s:%-5d0, cpu,
            args[2]-&gt;ip_saddr, args[4]-&gt;sctp_sport,
            args[2]-&gt;ip_daddr, args[4]-&gt;sctp_dport);
}

sctp:::receive
{
        printf(&quot; %3d %16s:%-5d &lt;- %16s:%-5d0, cpu,
            args[2]-&gt;ip_daddr, args[4]-&gt;sctp_dport,
            args[2]-&gt;ip_saddr, args[4]-&gt;sctp_sport);
}</pre><p>A script that logs SCTP association state changes as they occur:</p><pre>#pragma D option quiet
#pragma D option switchrate=10

int last[int];

dtrace:::BEGIN
{
        printf(&quot; %3s %12s  %-25s    %-25s0,
            &quot;CPU&quot;, &quot;DELTA(us)&quot;, &quot;OLD&quot;, &quot;NEW&quot;);
}

sctp:::state-change
/ last[args[1]-&gt;cs_cid] /
{
        this-&gt;elapsed = (timestamp - last[args[1]-&gt;cs_cid]) / 1000;
        printf(&quot; %3d %12d  %-25s -&gt; %-25s0, cpu, this-&gt;elapsed,
            sctp_state_string[args[5]-&gt;sctps_state],
            sctp_state_string[args[3]-&gt;sctps_state]);
        last[args[1]-&gt;cs_cid] = timestamp;
}

sctp:::state-change
/ last[args[1]-&gt;cs_cid] == 0 /
{
        printf(&quot; %3d %12s  %-25s -&gt; %-25s0, cpu, &quot;-&quot;,
            sctp_state_string[args[5]-&gt;sctps_state],
            sctp_state_string[args[3]-&gt;sctps_state]);
        last[args[1]-&gt;cs_cid] = timestamp;
}</pre> <h2>COMPATIBILITY</h2>
<p>The <code>sctp:::send</code>(), <code>sctp:::receive</code>(), and <code>sctp:::state-change</code>() probes are compatible with the <code>sctp</code> provider in Solaris. All other probes are only available in FreeBSD.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), dtrace_ip(4), dtrace_udp(4), dtrace_udplite(4), sctp(4), SDT(9)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Devin Teske &lt;<a href="mailto:dteske@FreeBSD.org">dteske@FreeBSD.org</a>&gt;.</p>
