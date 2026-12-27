---
title: "threadsnoop.bt(8)"
name: "threadsnoop-bt"
section: "8"
letter: "t"
url: "/docs/linux/man/8-threadsnoop-bt/"
description: "threadsnoop.bt – Trace thread creation via pthread_create(). Uses bpftrace/eBPF."
---

<p>threadsnoop.bt – Trace thread creation via pthread_create(). Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>threadsnoop.bt</code></pre><h2>DESCRIPTION</h2>
<p>threadsnoop traces calls to pthread_create(), showing this path of thread creation. This can be used for workload characterization and discovery, and is a companion to execsnoop.bt(8) which traces <a href="/docs/linux/man/2-execve/">execve</a>(2).</p>
<p>This works by tracing the pthread_create() from libpthread.so.0. The path to this library may need adjusting in the tool source to match your system.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace calls pthread_create():</dt> 
<dd># <b>threadsnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(ms)</dt> 
<dd>Elapsed time since the tool began tracing (in milliseconds).</dd> 
<dt>PID</dt> 
<dd>The process ID.</dd> 
<dt>COMM</dt> 
<dd>The process (thread) name.</dd> 
<dt>FUNC</dt> 
<dd>The name of the start routine, if the symbol is available, else a hex address for the start routine address.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Thread creation is expected to be low (&lt;&lt; 1000/s), so the overhead of this tool is expected to be negligible.</p> <h2>SOURCE</h2>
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
<p>execsnoop.bt(8)</p>
