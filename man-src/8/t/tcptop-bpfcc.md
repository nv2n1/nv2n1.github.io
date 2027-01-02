---
title: "tcptop-bpfcc(8)"
name: "tcptop-bpfcc"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcptop-bpfcc/"
description: "tcptop – Summarize TCP send/recv throughput by host. Top for TCP."
---

<p>tcptop – Summarize TCP send/recv throughput by host. Top for TCP.</p> <h2>SYNOPSIS</h2>
<pre><code>tcptop [-h] [-C] [-S] [-p PID] [--cgroupmap MAPPATH]
[--mntnsmap MAPPATH] [interval] [count] [-4 | -6]</code></pre><h2>DESCRIPTION</h2>
<p>This is top for TCP sessions.</p>
<p>This summarizes TCP send/receive Kbytes by host, and prints a summary that refreshes, along other system-wide metrics.</p>
<p>This uses dynamic tracing of kernel TCP send/receive functions, and will need to be updated to match kernel changes.</p>
<p>The traced TCP functions are usually called at a lower rate than per-packet functions, and therefore have lower overhead. The traced data is summarized in-kernel using a BPF map to further reduce overhead. At very high TCP event rates, the overhead may still be measurable. See the OVERHEAD section for more details.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print USAGE message.</dd> 
<dt>-C</dt> 
<dd>Don't clear the screen.</dd> 
<dt>-S</dt> 
<dd>Don't print the system summary line (load averages).</dd> 
<dt>-p PID</dt> 
<dd>Trace this PID only.</dd> 
<dt>--cgroupmap MAPPATH</dt> 
<dd>Trace cgroups in this BPF map only (filtered in-kernel).</dd> 
<dt>--mntnsmap MAPPATH</dt> 
<dd>Trace mount namespaces in this BPF map only (filtered in-kernel).</dd> 
<dt>interval</dt> 
<dd>Interval between updates, seconds (default 1).</dd> 
<dt>count</dt> 
<dd>Number of interval summaries (default is many).</dd> 
<dt>-4</dt> 
<dd>Trace IPv4 family only.</dd> 
<dt>-6</dt> 
<dd>Trace IPv6 family only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize TCP throughput by active sessions, 1 second refresh:</dt> 
<dd># <b>tcptop</b></dd> 
<dt>Don't clear the screen (rolling output), and 5 second summaries:</dt> 
<dd># <b>tcptop -C 5</b></dd> 
<dt>Trace PID 181 only, and don't clear the screen:</dt> 
<dd># <b>tcptop -Cp 181</b></dd> 
<dt>Trace a set of cgroups only (see special_filtering.md from bcc sources for more details):</dt> 
<dd># <b>tcptop --cgroupmap /sys/fs/bpf/test01</b></dd> 
<dt>Trace IPv4 family only:</dt> 
<dd># <b>tcptop -4</b></dd> 
<dt>Trace IPv6 family only:</dt> 
<dd># <b>tcptop -6</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>loadavg:</dt> 
<dd>The contents of /proc/loadavg</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>COMM</dt> 
<dd>Process name.</dd> 
<dt>LADDR</dt> 
<dd>Local address (IPv4), and TCP port</dd> 
<dt>RADDR</dt> 
<dd>Remote address (IPv4), and TCP port</dd> 
<dt>LADDR6</dt> 
<dd>Source address (IPv6), and TCP port</dd> 
<dt>RADDR6</dt> 
<dd>Destination address (IPv6), and TCP port</dd> 
<dt>RX_KB</dt> 
<dd>Received Kbytes</dd> 
<dt>TX_KB</dt> 
<dd>Transmitted Kbytes</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces all send/receives in TCP, high in the TCP/IP stack (close to the application) which are usually called at a lower rate than per-packet functions, lowering overhead. It also summarizes data in-kernel to further reduce overhead. These techniques help, but there may still be measurable overhead at high send/receive rates, eg, ~13% of one CPU at 100k events/sec. use funccount to count the kprobes in the tool to find out this rate, as the overhead is relative to the rate. Some sample production servers tested found total TCP event rates of 4k to 15k per second, and the CPU overhead at these rates ranged from 0.5% to 2.0% of one CPU. If your send/receive rate is low (eg, &lt;1000/sec) then the overhead is expected to be negligible; Test in a lab environment first.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>INSPIRATION</h2>
<p><a href="/docs/linux/man/1-top/">top</a>(1) by William LeFebvre</p> <h2>SEE ALSO</h2>
<p>tcpconnect(8), tcpaccept(8)</p>
