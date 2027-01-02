---
title: "tcpretrans-bpfcc(8)"
name: "tcpretrans-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpretrans-bpfcc/"
description: "tcpretrans – Trace or count TCP retransmits and TLPs. Uses Linux eBPF/bcc."
---

<p>tcpretrans – Trace or count TCP retransmits and TLPs. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpretrans [-h] [-s] [-l] [-c] [-4 | -6]</code></pre><h2>DESCRIPTION</h2>
<p>This traces TCP retransmits, showing address, port, and TCP state information, and sometimes the PID (although usually not, since retransmits are usually sent by the kernel on timeouts). To keep overhead very low, only the TCP retransmit functions are traced. This does not trace every packet (like <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) or a packet sniffer). Optionally, it can count retransmits over a user signalled interval to spot potentially dropping network paths the flows are traversing.</p>
<p>This uses dynamic tracing of the kernel tcp_retransmit_skb() and tcp_send_loss_probe() functions, and will need to be updated to match kernel changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-s</dt> 
<dd>Display TCP sequence numbers.</dd> 
<dt>-l</dt> 
<dd>Include tail loss probe attempts (in some cases the kernel may not complete the TLP send).</dd> 
<dt>-c</dt> 
<dd>Count occurring retransmits per flow.</dd> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace TCP retransmits:</dt> 
<dd># <b>tcpretrans</b></dd> 
<dt>Trace TCP retransmits and TLP attempts:</dt> 
<dd># <b>tcpretrans -l</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcpretrans -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcpretrans -6</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the retransmit.</dd> 
<dt>PID</dt> 
<dd>Process ID that was on-CPU. This is less useful than it might sound, as it may usually be 0, for the kernel, for timer-based retransmits.</dd> 
<dt>IP</dt> 
<dd>IP address family (4 or 6).</dd> 
<dt>LADDR</dt> 
<dd>Local IP address.</dd> 
<dt>LPORT</dt> 
<dd>Local port.</dd> 
<dt>T&gt;</dt> 
<dd>Type of event: R&gt; == retransmit, L&gt; == tail loss probe.</dd> 
<dt>RADDR</dt> 
<dd>Remote IP address.</dd> 
<dt>RPORT</dt> 
<dd>Remote port.</dd> 
<dt>STATE</dt> 
<dd>TCP session state.</dd> 
<dt>SEQ</dt> 
<dd>TCP sequence.</dd> 
<dt>RETRANSMITS</dt> 
<dd>Accumulated occurred retransmits since start.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Should be negligible: TCP retransmit events should be low (&lt;1000/s), and the low overhead this tool adds to each event should make the cost negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>tcpconnect(8), tcpaccept(8)</p>
