---
title: "syncsnoop.bt(8)"
name: "syncsnoop-bt"
section: "8"
letter: "s"
url: "/docs/linux/man/8-syncsnoop-bt/"
description: "syncsnoop.bt – Trace the sync() variety of syscalls. Uses bpftrace/eBPF."
---

<p>syncsnoop.bt – Trace the sync() variety of syscalls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>syncsnoop.bt</code></pre><h2>DESCRIPTION</h2>
<p>syncsnoop traces calls to sync() syscalls (sync(), fsync(), msync(), etc), which flushes file system cache and buffers to storage devices. These calls can cause performance perturbations, and it can be useful to know if they are happening, when they happen, and how frequently.</p>
<p>This works by tracing the sync() variety of syscalls via tracepoints.</p>
<p>This program is also a basic example of eBPF/bcc.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace calls to sync() syscalls:</dt> 
<dd># <b>syncsnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>A timestamp on the output, in &quot;HH:MM:SS&quot; format.</dd> 
<dt>PID</dt> 
<dd>The process ID that was on-CPU during the event.</dd> 
<dt>COMM</dt> 
<dd>The process name that was on-CPU during the event.</dd> 
<dt>EVENT</dt> 
<dd>The tracepoint name for the sync event.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces sync syscalls and prints output for each event. As the rate of this is generally expected to be low (&lt;&lt; 100/s), the overhead is also expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iostat/">iostat</a>(1)</p>
