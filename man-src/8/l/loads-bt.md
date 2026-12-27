---
title: "loads.bt(8)"
name: "loads-bt"
section: "8"
letter: "l"
url: "/docs/linux/man/8-loads-bt/"
description: "loads.bt – Prints load averages. Uses bpftrace/eBPF."
---

<p>loads.bt – Prints load averages. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>loads.bt</code></pre><h2>DESCRIPTION</h2>
<p>These are the same load averages printed by &quot;uptime&quot;, but to three decimal places instead of two (not that it really matters). This is really a demonstration of fetching and processing a kernel structure from bpftrace.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Print system load averages every second:</dt> 
<dd># <b>loads.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>HH:MM:SS</dt> 
<dd>Each output line includes time of printing in &quot;HH:MM:SS&quot; format.</dd> 
<dt>load averages:</dt> 
<dd>These are exponentially-damped moving sum averages of the system loads. Load is a measurement of demand on system resources, which include CPUs and other resources that are accessed with the kernel in an uninterruptible state (TASK_UNINTERRUPTIBLE), which includes types of disk I/O and lock accesses. Linux load averages originally reflected CPU demand only, as it does in other OSes, but this was changed in Linux 0.99.14. This demand measurement reflects not just the utilized resource, but also the queued demand (a saturation measurement). Finally, the three numbers are called the &quot;one-&quot;, &quot;five-&quot;, and &quot;fifteen-minute&quot; load averages, however these times are constants used in the exponentially-damping equation, and the load averages reflect load beyond these times. Were you expecting an accurate description of load averages in the man page of a bpftrace tool?</dd>
</dl> <h2>OVERHEAD</h2>
<p>Other than bpftrace startup time, negligible.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>REFERENCE</h2>
<p>For more on load averages, see:</p>
<p>http://www.brendangregg.com/blog/2017-08-08/linux-load-averages.html</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-uptime/">uptime</a>(1)</p>
