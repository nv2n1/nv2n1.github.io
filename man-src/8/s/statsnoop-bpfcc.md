---
title: "statsnoop-bpfcc(8)"
name: "statsnoop-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-statsnoop-bpfcc/"
description: "statsnoop – Trace stat() syscalls. Uses Linux eBPF/bcc."
---

<p>statsnoop – Trace stat() syscalls. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>statsnoop [-h] [-t] [-x] [-p PID]</code></pre><h2>DESCRIPTION</h2>
<p>statsnoop traces the different stat() syscalls, showing which processes are attempting to read information about which files. This can be useful for determining the location of config and log files, or for troubleshooting applications that are failing, especially on startup.</p>
<p>This works by tracing various kernel sys_stat() functions using dynamic tracing, and will need updating to match any changes to these functions.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-t</dt> 
<dd>Include a timestamp column: in seconds since the first event, with decimal places.</dd> 
<dt>-x</dt> 
<dd>Only print failed stats.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all stat() syscalls:</dt> 
<dd># <b>statsnoop</b></dd> 
<dt>Trace all stat() syscalls, and include timestamps:</dt> 
<dd># <b>statsnoop -t</b></dd> 
<dt>Trace only stat() syscalls that failed:</dt> 
<dd># <b>statsnoop -x</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>statsnoop -p 181</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the call, in seconds.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>FD</dt> 
<dd>File descriptor (if success), or -1 (if failed)</dd> 
<dt>ERR</dt> 
<dd>Error number (see the system's errno.h)</dd> 
<dt>PATH</dt> 
<dd>Open path</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel stat function and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. If you have an application that is calling a high rate of stat()s, then test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>opensnoop(1)</p>
