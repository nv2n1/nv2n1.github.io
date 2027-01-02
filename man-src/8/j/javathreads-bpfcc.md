---
title: "javathreads-bpfcc(8)"
name: "javathreads-bpfcc"
section: "8"
letter: "j"
url: "/docs/linux/man/8-javathreads-bpfcc/"
description: "uthreads, cthreads, javathreads – Trace thread creation events in Java or pthreads."
---

<p>uthreads, cthreads, javathreads – Trace thread creation events in Java or pthreads.</p> <h2>SYNOPSIS</h2>
<pre><code>cthreads [-h] [-v] pid javathreads [-h] [-v] pid uthreads [-h] [-l {c,java,none}] [-v] pid</code></pre><h2>DESCRIPTION</h2>
<p>This traces thread creation events in Java processes, or pthread creation events in any process. When a thread is created, its name or start address is printed.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l {c,java,none}</dt> 
<dd>The language to trace. C and none select tracing pthreads only, regardless of the runtime being traced.</dd> 
<dt>-v</dt> 
<dd>Print the resulting BPF program, for debugging purposes.</dd> 
<dt>pid</dt> 
<dd>The process id to trace.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace Java thread creations:</dt> 
<dd># <b>uthreads -l java 148</b></dd> 
<dt>Trace pthread creations:</dt> 
<dd># <b>uthreads 1802</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>The event's time in seconds from the beginning of the trace.</dd> 
<dt>ID</dt> 
<dd>The thread's ID. The information in this column depends on the runtime.</dd> 
<dt>TYPE</dt> 
<dd>Event type -- thread start, stop, or pthread event.</dd> 
<dt>DESCRIPTION</dt> 
<dd>The thread's name or start address function name.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Thread start and stop events are usually not very frequent, which makes this tool's overhead negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _example.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p>ustat(8), <a href="/docs/linux/man/8-trace/">trace</a>(8)</p>
