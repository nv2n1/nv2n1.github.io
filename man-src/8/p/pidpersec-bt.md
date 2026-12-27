---
title: "pidpersec.bt(8)"
name: "pidpersec-bt"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pidpersec-bt/"
description: "pidpersec.bt – Count new processes (via fork()). Uses bpftrace/eBPF."
---

<p>pidpersec.bt – Count new processes (via fork()). Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>pidpersec.bt</code></pre><h2>DESCRIPTION</h2>
<p>pidpersec shows how many new processes were created each second. There can be performance issues caused by many short-lived processes, which may not be visible in sampling tools like <a href="/docs/linux/man/1-top/">top</a>(1). pidpersec provides one way to investigate this behavior.</p>
<p>This works by tracing the tracepoint:sched:sched_process_fork tracepoint.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Count new processes, printing per-second summaries until Ctrl-C is hit:</dt> 
<dd># <b>pidpersec.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>1st</dt> 
<dd>Count of processes (after &quot;@&quot;)</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces kernel forks, and maintains an in-kernel count which is read asynchronously from user-space. As the rate of this is generally expected to be low (&lt;&lt; 1000/s), the overhead is also expected to be negligible.</p> <h2>SOURCE</h2>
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
<p><a href="/docs/linux/man/1-top/">top</a>(1)</p>
