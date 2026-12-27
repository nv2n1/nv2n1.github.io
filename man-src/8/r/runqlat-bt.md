---
title: "runqlat.bt(8)"
name: "runqlat-bt"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runqlat-bt/"
description: "runqlat.bt – CPU scheduler run queue latency as a histogram. Uses bpftrace/eBPF."
---

<p>runqlat.bt – CPU scheduler run queue latency as a histogram. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>runqlat.bt</code></pre><h2>DESCRIPTION</h2>
<p>This traces time spent waiting in the CPU scheduler for a turn on-CPU. This metric is often called run queue latency, or scheduler latency. This tool shows this latency as a power-of-2 histogram in nanoseconds, allowing multimodal distributions to be studied, as well as latency outliers.</p>
<p>This tool uses the sched tracepoints.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace CPU run queue latency system wide, printing a histogram on Ctrl-C:</dt> 
<dd># <b>runqlat.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>1st, 2nd</dt> 
<dd>This is a range of latency, in microseconds (shown in &quot;[...)&quot; set notation).</dd> 
<dt>3rd</dt> 
<dd>A column showing the count of scheduler events in this range.</dd> 
<dt>4th</dt> 
<dd>This is an ASCII histogram representing the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces scheduler functions, which can become very frequent. While eBPF has very low overhead, and this tool uses in-kernel maps for efficiency, the frequency of scheduler events for some workloads may be high enough that the overhead of this tool becomes significant. Measure in a lab environment to quantify the overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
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
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>runqlen.bt(8), <a href="/docs/linux/man/1-mpstat/">mpstat</a>(1), <a href="/docs/linux/man/1-pidstat/">pidstat</a>(1), <a href="/docs/linux/man/1-uptime/">uptime</a>(1)</p>
