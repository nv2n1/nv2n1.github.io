---
title: "ext4dist-bpfcc(8)"
name: "ext4dist-bpfcc"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext4dist-bpfcc/"
description: "ext4dist – Summarize ext4 operation latency. Uses Linux eBPF/bcc."
---

<p>ext4dist – Summarize ext4 operation latency. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>ext4dist [-h] [-T] [-m] [-p PID] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This tool summarizes time (latency) spent in common ext4 file operations: reads, writes, opens, and syncs, and presents it as a power-of-2 histogram. It uses an in-kernel eBPF map to store the histogram for efficiency.</p>
<p>Since this works by tracing the ext4_file_operations interface functions, it will need updating to match any changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Don't include timestamps on interval output.</dd> 
<dt>-m</dt> 
<dd>Output in milliseconds.</dd> 
<dt>-p PID</dt> 
<dd>Trace this PID only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace ext4 operation time, and print a summary on Ctrl-C:</dt> 
<dd># <b>ext4dist</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>ext4dist -p 181</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>ext4dist 1 10</b></dd> 
<dt>1 second summaries, printed in milliseconds</dt> 
<dd># <b>ext4dist -m 1</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>msecs</dt> 
<dd>Range of milliseconds for this bucket.</dd> 
<dt>usecs</dt> 
<dd>Range of microseconds for this bucket.</dd> 
<dt>count</dt> 
<dd>Number of operations in this time range.</dd> 
<dt>distribution</dt> 
<dd>ASCII representation of the distribution (the count column).</dd>
</dl> <h2>OVERHEAD</h2>
<p>This adds low-overhead instrumentation to these ext4 operations, including reads and writes from the file system cache. Such reads and writes can be very frequent (depending on the workload; eg, 1M/sec), at which point the overhead of this tool may become noticeable. Measure and quantify before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>ext4snoop(8)</p>
