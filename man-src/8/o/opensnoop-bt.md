---
title: "opensnoop.bt(8)"
name: "opensnoop-bt"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opensnoop-bt/"
description: "opensnoop.bt – Trace open(),openat(),openat2() syscalls. Uses bpftrace/eBPF."
---

<p>opensnoop.bt – Trace open(),openat(),openat2() syscalls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>opensnoop.bt -- [--depth=&lt;N&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>opensnoop traces the open(),openat(),openat2() syscall, showing which processes are attempting to open which files. This can be useful for determining the location of config and log files, or for troubleshooting applications that are failing, specially on startup.</p>
<p>This works by tracing the open(),openat(),openat2() syscall tracepoint.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>OPTIONS</h2>
<p>--depth=&lt;N&gt; Used to set the maximum supported path depth, default is 35.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all open(),openat(),openat2() syscalls:</dt> 
<dd># <b>opensnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<p>PID Process ID</p>
<dl> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>FD</dt> 
<dd>File descriptor (if success), or -1 (if failed)</dd> 
<dt>ERR</dt> 
<dd>Error number (see the system's errno.h)</dd> 
<dt>PATH</dt> 
<dd>Open path</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the open tracepoint and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. If you have an application that is calling a high rate of open()s, then test and understand overhead before use.</p> <h2>SOURCE</h2>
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
<p>Unstable - in development.</p> <h2>AUTHORS</h2>
<p>Brendan Gregg, Rong Tao &lt;rongtao@cestc.cn&gt;</p> <h2>SEE ALSO</h2>
<p>statsnoop.bt(8), execsnoop.bt(8)</p>
