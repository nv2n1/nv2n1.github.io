---
title: "xfsdist.bt(8)"
name: "xfsdist-bt"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfsdist-bt/"
description: "xfsdist.bt – Summarize XFS operation latency. Uses bpftrace/eBPF."
---

<p>xfsdist.bt – Summarize XFS operation latency. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>xfsdist.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool summarizes time (latency) spent in common XFS file operations: reads, writes, opens, and syncs, and presents it as a power-of-2 histogram. It uses an in-kernel eBPF map to store the histogram for efficiency.</p>
<p>Since this works by tracing the xfs_file_operations interface functions, it will need updating to match any changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace XFS operation time, and print a summary on Ctrl-C:</dt> 
<dd># <b>xfsdist.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>0th</dt> 
<dd>The operation name (shown in &quot;@[...]&quot;) is printed before each I/O histogram.</dd> 
<dt>1st, 2nd</dt> 
<dd>This is a range of latency, in microseconds (shown in &quot;[...)&quot; set notation).</dd> 
<dt>3rd</dt> 
<dd>A column showing the count of operations in this range.</dd> 
<dt>4th</dt> 
<dd>This is an ASCII histogram representing the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This adds low-overhead instrumentation to these XFS operations, including reads and writes from the file system cache. Such reads and writes can be very frequent (depending on the workload; eg, 1M/sec), at which point the overhead of this tool may become noticeable. Measure and quantify before use.</p> <h2>SOURCE</h2>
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
<p>biolatency.bt(8)</p>
