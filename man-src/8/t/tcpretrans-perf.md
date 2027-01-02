---
title: "tcpretrans-perf(8)"
name: "tcpretrans-perf"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpretrans-perf/"
description: "tcpretrans – show TCP retransmits, with address and other details. Uses Linux ftrace."
---

<p>tcpretrans – show TCP retransmits, with address and other details. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpretrans [-hsp]</code></pre><h2>DESCRIPTION</h2>
<p>This traces TCP retransmits that are sent by the system tcpretrans is executed from, showing address, port, and TCP state information, and sometimes the PID (although usually not, since retransmits are usually sent by the kernel on timeout events). To keep overhead low, only tcp_retransmit_skb() kernel calls are traced (this does not trace every packet).</p>
<p>This was written as a proof of concept for ftrace, for older Linux systems, and without kernel debuginfo. It uses dynamic tracing of tcp_retransmit_skb(), and reads /proc/net/tcp for socket details. Its use of dynamic tracing and CPU registers is an unstable platform-specific workaround, and may require modifications to work on different kernels and platforms. This would be better written using a tracer such as SystemTap, and will likely be rewritten in the future when certain tracing features are added to the Linux kernel.</p>
<p>When -l is used, this also uses dynamic tracing of tcp_send_loss_probe() and a register.</p>
<p>Currently only IPv4 is supported, on x86_64. If you try this on a different architecture, you'll likely need to adjust the register locations (search for %di).</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE and KPROBE CONFIG, tcp_retransmit_skb() kernel function. You may have these already have these on recent kernels. And Perl. TCP tail loss probes were added in Linux 3.10.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-s</dt> 
<dd>Include kernel stack traces.</dd> 
<dt>-l</dt> 
<dd>Include TCP tail loss probes.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace TCP retransmits</dt> 
<dd># <b>tcpretrans</b></dd> 
<dt>TIME</dt> 
<dd>Time of retransmit (may be rounded up to the nearest second).</dd> 
<dt>PID</dt> 
<dd>Process ID that was on-CPU. This is less useful than it might sound, as it may usually be 0, for the kernel, for timer-based retransmits.</dd> 
<dt>LADDR</dt> 
<dd>Local address.</dd> 
<dt>LPORT</dt> 
<dd>Local port.</dd> 
<dt>--</dt> 
<dd>Packet type: &quot;R&gt;&quot; for retransmit, and &quot;L&gt;&quot; for tail loss probe.</dd> 
<dt>RADDR</dt> 
<dd>Remote address.</dd> 
<dt>RPORT</dt> 
<dd>Remote port.</dd> 
<dt>STATE</dt> 
<dd>TCP session state.</dd>
</dl> <h2>OVERHEAD</h2>
<p>The CPU overhead is relative to the rate of TCP retransmits, and is designed to be low as this does not examine every packet. Once per second the /proc/net/tcp file is read, and a buffer of retransmit trace events is retrieved from the kernel and processed.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>tcpdump(1)</p>
