---
title: "syncsnoop-bpfcc(8)"
name: "syncsnoop-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-syncsnoop-bpfcc/"
description: "syncsnoop – Trace sync() syscall. Uses Linux eBPF/bcc."
---

<p>syncsnoop – Trace sync() syscall. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>syncsnoop</code></pre><h2>DESCRIPTION</h2>
<p>syncsnoop traces calls to sync(), which flushes file system buffers to storage devices. These calls can cause performance perturbations, and it can be useful to know if they are happening and how frequently.</p>
<p>This works by tracing the kernel sys_sync() function using dynamic tracing, and will need updating to match any changes to this function.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism.</p>
<p>This program is also a basic example of eBPF/bcc.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace calls to sync():</dt> 
<dd># <b>syncsnoop</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the call, in seconds.</dd> 
<dt>CALL</dt> 
<dd>Call traced.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel sync function and prints output for each event. As the rate of this is generally expected to be low (&lt;&lt; 100/s), the overhead is also expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, original BCC Python version Tiago Ilieve, CO-RE version</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iostat/">iostat</a>(1)</p>
