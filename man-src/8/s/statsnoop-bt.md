---
title: "statsnoop.bt(8)"
name: "statsnoop-bt"
section: "8"
letter: "s"
url: "/docs/linux/man/8-statsnoop-bt/"
description: "statsnoop.bt – Trace stat() syscalls. Uses bpftrace/eBPF."
---

<p>statsnoop.bt – Trace stat() syscalls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>statsnoop.bt</code></pre><h2>DESCRIPTION</h2>
<p>statsnoop traces the stat() syscall, showing which processes are attempting to stat which files. This can be useful for determining the location of config and log files, or for troubleshooting applications that are failing, specially on startup.</p>
<p>This traces the tracepoints for statfs(), statx(), newstat(), and newlstat(). These aren't the only the stat syscalls: if you are missing activity, you may need to add more variants.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all stat() syscalls:</dt> 
<dd># <b>statsnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<p>PID Process ID</p>
<dl> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>ERR</dt> 
<dd>Error number (see the system's errno.h)</dd> 
<dt>PATH</dt> 
<dd>Stat path</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the stat tracepoints and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. If you have an application that is calling a high rate of stat()s, then test and understand overhead before use.</p> <h2>SOURCE</h2>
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
<p>opensnoop.bt(8), execsnoop.bt(8)</p>
