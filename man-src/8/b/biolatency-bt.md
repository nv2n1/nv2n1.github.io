---
title: "biolatency.bt(8)"
name: "biolatency-bt"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biolatency-bt/"
description: "biolatency.bt – Block I/O latency as a histogram. Uses bpftrace/eBPF."
---

<p>biolatency.bt – Block I/O latency as a histogram. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>biolatency.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool summarizes time (latency) spent in block device I/O (disk I/O) as a power-of-2 histogram. This allows the distribution to be studied, including modes and outliers. There are often two modes, one for device cache hits and one for cache misses, which can be shown by this tool. Latency outliers will also be shown.</p>
<p>The original tool, which is retained as &quot;biolatency-kp.bt&quot;, currently works by dynamic tracing of the blk_account*() kernel functions, which will need updating to match any changes to these functions in future kernels versions.</p>
<p>The updated version of the tool utilizes tracepoints instead of kprobes so that it can be compatible with a wide range of kernel versions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace block device I/O (disk I/O), and print a latency histogram on Ctrl-C:</dt> 
<dd># <b>biolatency.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>1st, 2nd</dt> 
<dd>This is a range of latency, in microseconds (shown in &quot;[...)&quot; set notation).</dd> 
<dt>3rd</dt> 
<dd>A column showing the count of operations in this range.</dd> 
<dt>4th</dt> 
<dd>This is an ASCII histogram representing the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Since block device I/O usually has a relatively low frequency (&lt; 10,000/s), the overhead for this tool is expected to be negligible. For high IOPS storage systems, test and quantify before use.</p> <h2>SOURCE</h2>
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
<p>biosnoop.bt(8)</p>
