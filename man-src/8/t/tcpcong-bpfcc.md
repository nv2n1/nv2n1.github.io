---
title: "tcpcong-bpfcc(8)"
name: "tcpcong-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpcong-bpfcc/"
description: "tcpcong – Measure tcp congestion state duration. Uses Linux eBPF/bcc."
---

<p>tcpcong – Measure tcp congestion state duration. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>tcpcong [-h] [-T] [-L] [-R] [-u] [-d] [interval] [outputs]</code></pre><h2>DESCRIPTION</h2>
<p>this tool measures tcp sockets congestion control status duration, and prints a summary of tcp congestion state durations along with the number of total state changes.</p>
<p>It uses dynamic tracing of kernel tcp congestion control status updating functions, and will need to be updated to match kernel changes.</p>
<p>The traced functions are only called when there is congestion state update, and therefore have low overhead. we also use BPF map to store traced data to reduce overhead. See the OVERHEAD section for more details. Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a timestamp column.</dd> 
<dt>-L</dt> 
<dd>Specify local tcp port range.</dd> 
<dt>-R</dt> 
<dd>Specify remote tcp port range.</dd> 
<dt>-u</dt> 
<dd>Output in microseconds.</dd> 
<dt>-d</dt> 
<dd>Show congestion status duration distribution as histograms.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Show all tcp sockets congestion status duration until Ctrl-C:</dt> 
<dd># <b>tcpcongestdura</b></dd> 
<dt>Show all tcp sockets congestion status duration every 1 second and 10 times:</dt> 
<dd># <b>tcpcong 1 10</b></dd> 
<dt>Show only local port 3000-3006 congestion status duration every 1 second:</dt> 
<dd># <b>tcpcong -L 3000-3006 1</b></dd> 
<dt>Show only remote port 5000-5005 congestion status duration every 1 second:</dt> 
<dd># <b>tcpcong -R 5000-5005 1</b></dd> 
<dt>Show 1 second summaries, printed in microseconds, with timestamps:</dt> 
<dd># <b>tcpcong -uT 1</b></dd> 
<dt>Show all tcp sockets congestion status duration as histograms:</dt> 
<dd># <b>tcpcong -d</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>LAddrPort</dt> 
<dd>local ip address and tcp socket port.</dd> 
<dt>RAddrPort</dt> 
<dd>remote ip address and tcp socket port.</dd> 
<dt>Open_us</dt> 
<dd>Total duration in open status for microseconds.</dd> 
<dt>Dod_us</dt> 
<dd>Total duration in disorder status for microseconds.</dd> 
<dt>Rcov_us</dt> 
<dd>Total duration in recovery status for microseconds.</dd> 
<dt>Cwr_us</dt> 
<dd>Total duration in cwr status for microseconds.</dd> 
<dt>Los_us</dt> 
<dd>Total duration in loss status for microseconds.</dd> 
<dt>Open_ms</dt> 
<dd>Total duration in open status for milliseconds.</dd> 
<dt>Dod_ms</dt> 
<dd>Total duration in disorder status for milliseconds.</dd> 
<dt>Rcov_ms</dt> 
<dd>Total duration in recovery status for milliseconds.</dd> 
<dt>Cwr_ms</dt> 
<dd>Total duration in cwr status for milliseconds.</dd> 
<dt>Loss_ms</dt> 
<dd>Total duration in loss status for milliseconds.</dd> 
<dt>Chgs</dt> 
<dd>Total number of status change.</dd> 
<dt>usecs</dt> 
<dd>Range of microseconds for this bucket.</dd> 
<dt>msecs</dt> 
<dd>Range of milliseconds for this bucket.</dd> 
<dt>count</dt> 
<dd>Number of congestion status in this time range.</dd> 
<dt>distribution</dt> 
<dd>ASCII representation of the distribution (the count column).</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel tcp congestion status change functions. As called rate per second of these functions per socket is low(&lt;10000), the overhead is also expected to be negligible. If you have an application that will create thousands of tcp connections, then test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>jacky gan</p> <h2>SEE ALSO</h2>
<p>tcpretrans(8), tcpconnect(8), tcptop(8), tcpdrop(8)</p>
