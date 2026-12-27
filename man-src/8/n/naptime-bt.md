---
title: "naptime.bt(8)"
name: "naptime-bt"
section: "8"
letter: "n"
url: "/docs/linux/man/8-naptime-bt/"
description: "naptime.bt – Trace voluntary sleep calls. Uses bpftrace/eBPF."
---

<p>naptime.bt – Trace voluntary sleep calls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>naptime.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces application sleeps, and can be used for debugging high latency that may be caused by deliberate sleeps placed in application routines, especially administration scripts.</p>
<p>This tool works by tracing the <a href="/docs/linux/man/2-nanosleep/">nanosleep</a>(2) syscall using the syscall tracepoints.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace application sleeps via <a href="/docs/linux/man/2-nanosleep/">nanosleep</a>(2):</dt> 
<dd># <b>naptime.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>A timestamp in HH:MM:SS format.</dd> 
<dt>PPID</dt> 
<dd>Parent process ID.</dd> 
<dt>PCOMM</dt> 
<dd>Parent process name.</dd> 
<dt>PID</dt> 
<dd>The sleeping process ID.</dd> 
<dt>COMM</dt> 
<dd>The sleeping process name.</dd> 
<dt>SECONDS</dt> 
<dd>The requested duration of the sleep.</dd>
</dl> <h2>OVERHEAD</h2>
<p><a href="/docs/linux/man/2-nanosleep/">nanosleep</a>(2) calls are expected to be low frequency (&lt;&lt; 100/s), so the overhead of this tool is expected to be negligible.</p> <h2>SOURCE</h2>
<p>This tool originated from the book &quot;BPF Performance Tools&quot;, published by Addison Wesley (2019):</p>
<dl> 
 
<dd>http://www.brendangregg.com/bpf-performance-tools-book.html</dd>
</dl>
<p>See the book for more documentation on this tool.</p>
<p>This version is in the bpftrace repository:</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>capable.bt(8)</p>
