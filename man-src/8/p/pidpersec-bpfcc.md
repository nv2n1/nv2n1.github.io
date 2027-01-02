---
title: "pidpersec-bpfcc(8)"
name: "pidpersec-bpfcc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pidpersec-bpfcc/"
description: "pidpersec – Count new processes (via fork()). Uses Linux eBPF/bcc."
---

<p>pidpersec – Count new processes (via fork()). Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>pidpersec</code></pre><h2>DESCRIPTION</h2>
<p>pidpersec shows how many new processes were created each second. There can be performance issues caused by many short-lived processes, which may not be visible in sampling tools like <a href="/docs/linux/man/1-top/">top</a>(1). pidpersec provides one way to investigate this behavior.</p>
<p>This works by tracing the kernel sched_fork() function using dynamic tracing, and will need updating to match any changes to this function.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Count new processes created each second:</dt> 
<dd># <b>pidpersec</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel fork function, and maintains an in-kernel count which is read asynchronously from user-space. As the rate of this is generally expected to be low (&lt;&lt; 1000/s), the overhead is also expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-top/">top</a>(1)</p>
