---
title: "killsnoop-perf(8)"
name: "killsnoop-perf"
section: "8"
letter: "k"
url: "/docs/linux/man/8-killsnoop-perf/"
description: "killsnoop – trace kill() syscalls with process and signal details. Uses Linux ftrace."
---

<p>killsnoop – trace kill() syscalls with process and signal details. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>killsnoop [-hst] [-d secs] [-p pid] [-n name]</code></pre><h2>DESCRIPTION</h2>
<p>This traces kill() syscalls, showing which process killed which pid and returns the returncode (0 for success, -1 for error).</p>
<p>This implementation is designed to work on older kernel versions, and without kernel debuginfo. It works by dynamic tracing of the return value of kill() and associating it with the previous kill() syscall return. This approach is kernel version specific, and may not work on your version. It is a workaround, and proof of concept for ftrace, until more kernel tracing functionality is available.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE and KPROBE CONFIG, syscalls:sys_enter_kill and syscalls:sys_exit_kill kernel tracepoints (you may already have these on recent kernels) and awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d secs</dt> 
<dd>Set the duration of tracing, in seconds. Trace output will be buffered and printed at the end. This also reduces overheads by buffering in-kernel, instead of printing events as they occur. <p>The ftrace buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size.</p> </dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-n name</dt> 
<dd>Only show processes matching this process name. Partial strings and regular expressions are allowed. This is post-filtered using awk.</dd> 
<dt>-p PID</dt> 
<dd>Only trace this process ID. This is filtered in-kernel.</dd> 
<dt>-s</dt> 
<dd>Use human readable signal names, instead of signal numbers.</dd> 
<dt>-t</dt> 
<dd>Include timestamps, in seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all kill() syscalls with details:</dt> 
<dd># <b>killsnoop</b></dd> 
<dt>Trace kill() syscalls with readable signal names, and times:</dt> 
<dd># <b>killsnoop -st</b></dd> 
<dt>Track kill() syscalls for processes named &quot;httpd&quot;:</dt> 
<dd># <b>killsnoop -n httpd</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIMEs</dt> 
<dd>Time of open() completion, in units of seconds.</dd> 
<dt>COMM</dt> 
<dd>Process name (if known) of the process that issued the signal.</dd> 
<dt>PID</dt> 
<dd>Process ID that issued the signal.</dd> 
<dt>TPID</dt> 
<dd>Target PID for the signal.</dd> 
<dt>SIGNAL</dt> 
<dd>Signal number sent to the target process, or name if -s is used.</dd> 
<dt>RETURN</dt> 
<dd>Return status: 0 for success, -1 for failure.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This reads and kill() syscalls as they occur. For high rates of kills (&gt; 500/s), the overhead may begin to be measurable, however, the rate is unlikely to get this high. And if it is: you should investigate why. Test yourself. You can also use the -d mode to buffer output, reducing overheads.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Martin Probst</p> <h2>SEE ALSO</h2>
<p>tpoint(8), execsnoop(8), opensnoop(8)</p>
