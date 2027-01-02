---
title: "tcpaccept-bpfcc(8)"
name: "tcpaccept-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpaccept-bpfcc/"
description: "tcpaccept – Trace TCP passive connections (accept()). Uses Linux eBPF/bcc."
---

<p>tcpaccept – Trace TCP passive connections (accept()). Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpaccept [-h] [-T] [-t] [-p PID] [-P PORTS] [-4 | -6] [--cgroupmap MAPPATH] [--mntnsmap MAPPATH]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces passive TCP connections (eg, via an accept() syscall; connect() are active connections). This can be useful for general troubleshooting to see what new connections the local server is accepting.</p>
<p>This uses dynamic tracing of the kernel inet_csk_accept() socket function (from tcp_prot.accept), and will need to be modified to match kernel changes.</p>
<p>This tool only traces successful TCP accept()s. Connection attempts to closed ports will not be shown (those can be traced via other functions).</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a time column on output (HH:MM:SS).</dd> 
<dt>-t</dt> 
<dd>Include a timestamp column.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-P PORTS</dt> 
<dd>Comma-separated list of local ports to trace (filtered in-kernel).</dd> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd> 
<dt>--cgroupmap MAPPATH</dt> 
<dd>Trace cgroups in this BPF map only (filtered in-kernel).</dd> 
<dt>--mntnsmap MAPPATH</dt> 
<dd>Trace mount namespaces in this BPF map only (filtered in-kernel).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all passive TCP connections (accept()s):</dt> 
<dd># <b>tcpaccept</b></dd> 
<dt>Trace all TCP accepts, and include timestamps:</dt> 
<dd># <b>tcpaccept -t</b></dd> 
<dt>Trace connections to local ports 80 and 81 only:</dt> 
<dd># <b>tcpaccept -P 80,81</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>tcpaccept -p 181</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcpaccept -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcpaccept -6</b></dd> 
<dt>Trace a set of cgroups only (see special_filtering.md from bcc sources for more details):</dt> 
<dd># <b>tcpaccept --cgroupmap /sys/fs/bpf/test01</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the event, in HH:MM:SS format.</dd> 
<dt>TIME(s)</dt> 
<dd>Time of the event, in seconds.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>IP</dt> 
<dd>IP address family (4 or 6)</dd> 
<dt>RADDR</dt> 
<dd>Remote IP address.</dd> 
<dt>RPORT</dt> 
<dd>Remote port</dd> 
<dt>LADDR</dt> 
<dd>Local IP address.</dd> 
<dt>LPORT</dt> 
<dd>Local port</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel inet_csk_accept function and prints output for each event. The rate of this depends on your server application. If it is a web or proxy server accepting many tens of thousands of connections per second, then the overhead of this tool may be measurable (although, still a lot better than tracing every packet). If it is less than a thousand a second, then the overhead is expected to be negligible. Test and understand this overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>tcptracer(8), tcpconnect(8), funccount(8), <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p>
