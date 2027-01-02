---
title: "tcpstates-bpfcc(8)"
name: "tcpstates-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpstates-bpfcc/"
description: "tcpstates – Trace TCP session state changes with durations. Uses Linux eBPF/bcc."
---

<p>tcpstates – Trace TCP session state changes with durations. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpstates [-h] [-T] [-t] [-w] [-s] [-D PORTS] [-L PORTS] [-Y] [-4 | -6]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces TCP session state changes while tracing, and prints details including the duration in each state. This can help explain the latency of TCP connections: whether the time is spent in the ESTABLISHED state (data transfer), or initialization state (SYN_SENT), etc.</p>
<p>This tool works using the sock:inet_sock_set_state tracepoint, which was added to Linux 4.16. Linux 4.16 also included extra state transitions so that all TCP transitions could be observed by this tracepoint.</p>
<p>Only TCP state changes are traced, so it is expected that the overhead of this tool is much lower than typical send/receive tracing.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc, and the sock:inet_sock_set_state tracepoint.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-s</dt> 
<dd>Comma separated values output (parseable).</dd> 
<dt>-t</dt> 
<dd>Include a timestamp column (seconds).</dd> 
<dt>-T</dt> 
<dd>Include a time column (HH:MM:SS).</dd> 
<dt>-w</dt> 
<dd>Wide column output (fits IPv6 addresses).</dd> 
<dt>-L PORTS</dt> 
<dd>Comma-separated list of local ports to trace (filtered in-kernel).</dd> 
<dt>-D PORTS</dt> 
<dd>Comma-separated list of destination ports to trace (filtered in-kernel).</dd> 
<dt>-Y</dt> 
<dd>Log session state changes to the systemd journal.</dd> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all TCP sessions, and show all state changes:</dt> 
<dd># <b>tcpstates</b></dd> 
<dt>Include a timestamp column, and wide column output:</dt> 
<dd># <b>tcpstates -tw</b></dd> 
<dt>Trace connections to local ports 80 and 81 only:</dt> 
<dd># <b>tcpstates -L 80,81</b></dd> 
<dt>Trace connections to remote port 80 only:</dt> 
<dd># <b>tcpstates -D 80</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcpstates -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcpstates -6</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the change, in HH:MM:SS format.</dd> 
<dt>TIME(s)</dt> 
<dd>Time of the change, in seconds.</dd> 
<dt>C-PID</dt> 
<dd>The current on-CPU process ID. This may show the process that owns the TCP session if the state change executes in synchronous process context, else it is likely to show the kernel (asynchronous state change).</dd> 
<dt>C-COMM</dt> 
<dd>The current on-CPU process name. This may show the process that owns the TCP session if the state change executes in synchronous process context, else it is likely to show the kernel (asynchronous state change).</dd> 
<dt>IP</dt> 
<dd>IP address family (4 or 6)</dd> 
<dt>LADDR</dt> 
<dd>Local IP address.</dd> 
<dt>RADDR</dt> 
<dd>Remote IP address.</dd> 
<dt>LPORT</dt> 
<dd>Local port.</dd> 
<dt>RPORT</dt> 
<dd>Remote port.</dd> 
<dt>OLDSTATE</dt> 
<dd>Previous TCP state.</dd> 
<dt>NEWSTATE</dt> 
<dd>New TCP state.</dd> 
<dt>MS</dt> 
<dd>Duration of this state.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel TCP set state function, which should be called much less often than send/receive tracing, and therefore have lower overhead. The overhead of the tool is relative to the rate of new TCP sessions: if this is high, over 10,000 per second, then there may be noticeable overhead just to print out 10k lines of formatted output per second.</p>
<p>You can find out the rate of new TCP sessions using &quot;sar -n TCP 1&quot;, and adding the active/s and passive/s columns.</p>
<p>As always, test and understand this tools overhead for your types of workloads before production use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>tcpaccept(8), tcpconnect(8), tcptop(8), tcplife(8)</p>
