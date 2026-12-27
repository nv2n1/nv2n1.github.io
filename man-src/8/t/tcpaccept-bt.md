---
title: "tcpaccept.bt(8)"
name: "tcpaccept-bt"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpaccept-bt/"
description: "tcpaccept.bt – Trace TCP passive connections (accept()). Uses bpftrace/eBPF"
---

<p>tcpaccept.bt – Trace TCP passive connections (accept()). Uses bpftrace/eBPF</p> <h2>SYNOPSIS</h2>
<pre><code>tcpaccept.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces passive TCP connections (eg, via an accept() syscall; connect() are active connections). This can be useful for general troubleshooting to see what new connections the local server is accepting.</p>
<p>This uses dynamic tracing of the kernel inet_csk_accept() socket function (from tcp_prot.accept), and will need to be modified to match kernel changes.</p>
<p>This tool only traces successful TCP accept()s. Connection attempts to closed ports will not be shown (those can be traced via other functions).</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all passive TCP connections (accept()s):</dt> 
<dd># <b>tcpaccept.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the call, in HH:MM:SS format.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>RADDR</dt> 
<dd>Remote IP address.</dd> 
<dt>RPORT</dt> 
<dd>Remote port.</dd> 
<dt>LADDR</dt> 
<dd>Local IP address.</dd> 
<dt>LPORT</dt> 
<dd>Local port</dd> 
<dt>BL</dt> 
<dd>Current accept backlog vs maximum backlog</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel inet_csk_accept function and prints output for each event. The rate of this depends on your server application. If it is a web or proxy server accepting many tens of thousands of connections per second, then the overhead of this tool may be measurable (although, still a lot better than tracing every packet). If it is less than a thousand a second, then the overhead is expected to be negligible. Test and understand this overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool may provide more options and customizations.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, adapted for bpftrace by Dale Hamel</p> <h2>SEE ALSO</h2>
<p>tcpconnect.bt(8), funccount(8), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p>
