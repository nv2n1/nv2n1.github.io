---
title: "tcprtt-bpfcc(8)"
name: "tcprtt-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcprtt-bpfcc/"
description: "tcprtt – Trace TCP RTT of established connections. Uses Linux eBPF/bcc."
---

<p>tcprtt – Trace TCP RTT of established connections. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>tcprtt [-h] [-T] [-D] [-m] [-p LPORT] [-P RPORT] [-a LADDR] [-A RADDR] [-i INTERVAL] [-d DURATION] [-b] [-B] [-e] [-4 | -6]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces established connections RTT(round-trip time) to analyze the quality of network. This can be useful for general troubleshooting to distinguish the network latency is from user process or physical network.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a time column on output (HH:MM:SS).</dd> 
<dt>-D</dt> 
<dd>Show debug infomation of bpf text.</dd> 
<dt>-m</dt> 
<dd>Output histogram in milliseconds.</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print output every interval seconds.</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace in seconds.</dd> 
<dt>-p LPORT</dt> 
<dd>Filter for local port.</dd> 
<dt>-P RPORT</dt> 
<dd>Filter for remote port.</dd> 
<dt>-a LADDR</dt> 
<dd>Filter for local address.</dd> 
<dt>-A RADDR</dt> 
<dd>Filter for remote address.</dd> 
<dt>-b</dt> 
<dd>Show sockets histogram by local address.</dd> 
<dt>-B</dt> 
<dd>Show sockets histogram by remote address.</dd> 
<dt>-e</dt> 
<dd>Show extension summary(average).</dd> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace TCP RTT and print 1 second summaries, 10 times:</dt> 
<dd># <b>tcprtt -i 1 -d 10</b></dd> 
<dt>Summarize in millisecond, and timestamps:</dt> 
<dd># <b>tcprtt -m -T</b></dd> 
<dt>Only trace TCP RTT for remote address 192.168.1.100 and remote port 80:</dt> 
<dd># <b>tcprtt -i 1 -d 10 -A 192.168.1.100 -P 80</b></dd> 
<dt>Trace local port and show a breakdown of remote hosts RTT:</dt> 
<dd># <b>tcprtt -i 3 --lport 80 --byraddr</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcprtt -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcprtt -6</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel tcp_rcv_established function and collects TCP RTT. The rate of this depends on your server application. If it is a web or proxy server accepting many tens of thousands of connections per second.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>zhenwei pi</p> <h2>SEE ALSO</h2>
<p>tcptracer(8), tcpconnect(8), funccount(8), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p>
