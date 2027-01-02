---
title: "opensnoop-perf(8)"
name: "opensnoop-perf"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opensnoop-perf/"
description: "opensnoop – trace open() syscalls with file details. Uses Linux ftrace."
---

<p>opensnoop – trace open() syscalls with file details. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>opensnoop [-htx] [-d secs] [-p pid] [-L tid] [-n name] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>This traces open() syscalls, showing the file name (pathname) and returned file descriptor number (or -1, for error).</p>
<p>This implementation is designed to work on older kernel versions, and without kernel debuginfo. It works by dynamic tracing of the return value of getname() as a string, and associating it with the following open() syscall return. This approach is kernel version specific, and may not work on your version. It is a workaround, and proof of concept for ftrace, until more kernel tracing functionality is available.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE and KPROBE CONFIG, the syscalls:sys_exit_open tracepoint, and the getname() kernel function. You may already have these enabled and available on recent Linux kernels. And awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d secs</dt> 
<dd>Set the duration of tracing, in seconds. Trace output will be buffered and printed at the end. This also reduces overheads by buffering in-kernel, instead of printing events as they occur. <p>The ftrace buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size.</p> </dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-n name</dt> 
<dd>Only show processes matching this process name. Partial strings and regular expressions are allowed. This is post-filtered using awk.</dd> 
<dt>-p PID</dt> 
<dd>Only trace this process ID. This is filtered in-kernel.</dd> 
<dt>-L TID</dt> 
<dd>Only trace this thread ID. This is filtered in-kernel.</dd> 
<dt>-t</dt> 
<dd>Include timestamps, in seconds.</dd> 
<dt>-x</dt> 
<dd>Only print failed open()s.</dd> 
<dt>filename</dt> 
<dd>Only show open()s which match this filename. Partial strings and regular expressions are allowed. This is post-filtered using awk.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all open() syscalls with details:</dt> 
<dd># <b>opensnoop</b></dd> 
<dt>Only trace open()s for PID 81:</dt> 
<dd># <b>opensnoop -p 81</b></dd> 
<dt>Trace failed open() syscalls:</dt> 
<dd># <b>opensnoop -x</b></dd> 
<dt>Trace open() syscalls for filenames containing &quot;conf&quot;:</dt> 
<dd># <b>opensnoop conf</b></dd> 
<dt>Trace open() syscalls for filenames ending in &quot;log&quot;:</dt> 
<dd># <b>opensnoop 'log$'</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIMEs</dt> 
<dd>Time of open() completion, in units of seconds.</dd> 
<dt>COMM</dt> 
<dd>Process name (if known).</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>FD</dt> 
<dd>File descriptor. If this is a successful open, the file descriptor number is shown. If this is unsuccessful, -1 is shown. Numbers beginning with 0x are hexadecimal.</dd> 
<dt>FILE</dt> 
<dd>Filename (pathname) used by the open() syscall.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This reads and open() syscalls and getname() kernel functions as they occur. For high rates of opens (&gt; 500/s), the overhead may begin to be measurable. Test yourself. You can use the -d mode to buffer output, reducing overheads.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>execsnoop(8), <a href="/docs/linux/man/1-strace/">strace</a>(1)</p>
