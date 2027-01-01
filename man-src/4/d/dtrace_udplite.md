---
title: "dtrace_udplite(4)"
name: "dtrace_udplite"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dtrace_udplite/"
description: "dtrace_udplite – a DTrace provider for tracing events related to the UDP-Lite protocol"
---

<p><code>dtrace_udplite</code> – a DTrace provider for tracing events related to the UDP-Lite protocol</p> <h2>SYNOPSIS</h2>
<pre><code>udplite:::receive(pktinfo_t *, csinfo_t *, ipinfo_t *, udplitesinfo_t *, udpliteinfo_t *);
udplite:::send(pktinfo_t *, csinfo_t *, ipinfo_t *, udplitesinfo_t *, udpliteinfo_t *);</code></pre><h2>DESCRIPTION</h2>
<p>The DTrace <code>udplite</code> provider allows users to trace events in the udplite(4) protocol implementation. The <code>udplite:::send</code>() probe fires whenever the kernel prepares to transmit a UDP-Lite packet, and the <code>udplite:::receive</code>() probe fires whenever the kernel receives a UDP-Lite packet, unless the UDP-Lite header is incomplete, the destination port is 0, the length field is invalid, or the checksum is wrong. The arguments to these probes can be used to obtain detailed information about the IP and UDP-Lite headers of the corresponding packet.</p> <h2>ARGUMENTS</h2>
<p>The <var>pktinfo_t</var> argument is currently unimplemented and is included for compatibility with other implementations of this provider. Its fields are:</p> <dl> 
<dt><var>uintptr_t pkt_addr</var></dt> 
<dd>Always set to 0.</dd>
</dl> <p>The <var>csinfo_t</var> argument is currently unimplemented and is included for compatibility with other implementations of this provider. Its fields are:</p> <dl> 
<dt><var>uintptr_t cs_addr</var></dt> 
<dd>Always set to 0.</dd> 
<dt><var>uint64_t cs_cid</var></dt> 
<dd>A pointer to the <var>struct inpcb</var> for this packet, or <code>NULL</code>.</dd> 
<dt><var>pid_t cs_pid</var></dt> 
<dd>Always set to 0.</dd>
</dl> <p>The <var>ipinfo_t</var> argument contains IP fields common to both IPv4 and IPv6 packets. Its fields are:</p> <dl> 
<dt><var>uint8_t ip_ver</var></dt> 
<dd>IP version of the packet, 4 for IPv4 packets and 6 for IPv6 packets.</dd> 
<dt><var>uint32_t ip_plength</var></dt> 
<dd>IP payload size. This does not include the size of the IP header or IPv6 option headers.</dd> 
<dt><var>string ip_saddr</var></dt> 
<dd>IP source address.</dd> 
<dt><var>string ip_daddr</var></dt> 
<dd>IP destination address.</dd>
</dl> <p>The <var>udplitesinfo_t</var> argument contains the state of the UDP-Lite connection associated with the packet. Its fields are:</p> <dl> 
<dt><var>uintptr_t udplites_addr</var></dt> 
<dd>Pointer to the <var>struct inpcb</var> containing the IP state for the associated socket.</dd> 
<dt><var>uint16_t udplites_lport</var></dt> 
<dd>Local UDP-Lite port.</dd> 
<dt><var>uint16_t udplites_rport</var></dt> 
<dd>Remote UDP-Lite port.</dd> 
<dt><var>string udplites_laddr</var></dt> 
<dd>Local IPv4 or IPv6 address.</dd> 
<dt><var>string udplites_raddr</var></dt> 
<dd>Remote IPv4 or IPv6 address.</dd>
</dl> <p>The <var>udpliteinfo_t</var> argument is the raw UDP-Lite header of the packet, with all fields in host order. Its fields are:</p> <dl> 
<dt><var>uint16_t udplite_sport</var></dt> 
<dd>Source UDP-Lite port.</dd> 
<dt><var>uint16_t udplite_dport</var></dt> 
<dd>Destination UDP-Lite port.</dd> 
<dt><var>uint16_t udplite_coverage</var></dt> 
<dd>Checksum coverage of the UDP-Lite header, in bytes, or 0 for full coverage.</dd> 
<dt><var>uint16_t udplite_checksum</var></dt> 
<dd>A checksum of the UDP-Lite header and payload, or 0 if no checksum was calculated.</dd> 
<dt><var>struct udplitehdr *udplite_hdr</var></dt> 
<dd>A pointer to the raw UDP-Lite header.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/lib/dtrace/udplite.d</dt> 
<dd>DTrace type and translator definitions for the <code>udplite</code> provider.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following script counts transmitted packets by destination port.</p> <pre>udplite:::send
{
        @num[args[4]-&gt;udplite_dport] = count();
}</pre> <p>This script will print some details of each UDP-Lite packet as it is sent or received by the kernel:</p> <pre>#pragma D option quiet
#pragma D option switchrate=10Hz

dtrace:::BEGIN
{
        printf(&quot; %10s %36s    %-36s %6s\n&quot;, &quot;DELTA(us)&quot;, &quot;SOURCE&quot;,
            &quot;DEST&quot;, &quot;COV&quot;);
        last = timestamp;
}

udplite:::send
{
        this-&gt;elapsed = (timestamp - last) / 1000;
        self-&gt;dest = strjoin(strjoin(args[2]-&gt;ip_daddr, &quot;:&quot;),
             lltostr(args[4]-&gt;udplite_dport));
        printf(&quot; %10d %30s:%-5d -&gt; %-36s %6d\n&quot;, this-&gt;elapsed,
            args[2]-&gt;ip_saddr, args[4]-&gt;udplite_sport,
            self-&gt;dest, args[4]-&gt;udplite_coverage);
        last = timestamp;
}

udplite:::receive
{
        this-&gt;elapsed = (timestamp - last) / 1000;
        self-&gt;dest = strjoin(strjoin(args[2]-&gt;ip_saddr, &quot;:&quot;),
             lltostr(args[4]-&gt;udplite_sport));
        printf(&quot; %10d %30s:%-5d &lt;- %-36s %6d\n&quot;, this-&gt;elapsed,
            args[2]-&gt;ip_daddr, args[4]-&gt;udplite_dport,
            self-&gt;dest, args[4]-&gt;udplite_coverage);
        last = timestamp;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), dtrace_ip(4), dtrace_sctp(4), dtrace_tcp(4), dtrace_udp(4), udplite(4), SDT(9)</p> <h2>HISTORY</h2>
<p>The <code>udplite</code> provider first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Mark Johnston &lt;<a href="mailto:markj@FreeBSD.org">markj@FreeBSD.org</a>&gt; and <br/> Michael Tuexen &lt;<a href="mailto:tuexen@FreeBSD.org">tuexen@FreeBSD.org</a>&gt;.</p>
