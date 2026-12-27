---
title: "runqlen.bt(8)"
name: "runqlen-bt"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runqlen-bt/"
description: "runqlen.bt – CPU scheduler run queue length as a histogram. Uses bpftrace/eBPF."
---

<p>runqlen.bt – CPU scheduler run queue length as a histogram. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>runqlen.bt</code></pre><h2>DESCRIPTION</h2>
<p>This program summarizes scheduler queue length as a histogram, and can also show run queue occupancy. It works by sampling the run queue length on all CPUs at 99 Hertz.</p>
<p>This tool can be used to identify imbalances, eg, when processes are bound to CPUs causing queueing, or interrupt mappings causing the same.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace CPU run queue length system wide, printing a histogram on Ctrl-C:</dt> 
<dd># <b>runqlen.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>1st, 2nd</dt> 
<dd>The run queue length is shown in the first field (after &quot;[&quot;).</dd> 
<dt>3rd</dt> 
<dd>A column showing the count of samples in for that length.</dd> 
<dt>4th</dt> 
<dd>This is an ASCII histogram representing the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This samples scheduler structs at 99 Hertz across all CPUs. Relatively, this is a low rate of events, and the overhead of this tool is expected to be near zero.</p> <h2>SOURCE</h2>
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
<p>runqlat.bt(8), <a href="/docs/linux/man/1-mpstat/">mpstat</a>(1), <a href="/docs/linux/man/1-pidstat/">pidstat</a>(1), <a href="/docs/linux/man/1-uptime/">uptime</a>(1)</p>
