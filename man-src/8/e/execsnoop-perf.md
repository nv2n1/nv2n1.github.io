---
title: "execsnoop-perf(8)"
name: "execsnoop-perf"
section: "8"
letter: "e"
url: "/docs/linux/man/8-execsnoop-perf/"
description: "execsnoop – trace process exec() with arguments. Uses Linux ftrace."
---

<p>execsnoop – trace process exec() with arguments. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>execsnoop [-hrt] [-a argc] [-d secs] [name]</code></pre><h2>DESCRIPTION</h2>
<p>execsnoop traces process execution, showing PID, PPID, and argument details if possible.</p>
<p>This traces exec() from the fork()-&gt;exec() sequence, which means it won't catch new processes that only fork(). With the -r option, it will also catch processes that re-exec. It makes a best-effort attempt to retrieve the program arguments and PPID; if these are unavailable, 0 and &quot;[?]&quot; are printed respectively. There is also a limit to the number of arguments printed (by default, 8), which can be increased using -a.</p>
<p>This implementation is designed to work on older kernel versions, and without kernel debuginfo. It works by dynamic tracing an execve kernel function to read the arguments from the %si register. The stub_execve() function is tried first, and then the do_execve() function. The sched:sched_process_fork tracepoint, is used for the PPID. Tracing registers and kernel functions is an unstable technique, and this tool may not work for some kernels or platforms.</p>
<p>This program is a workaround that should be improved in the future when other kernel capabilities are made available. If you need a more reliable tool now, then consider other tracing alternatives (eg, SystemTap). This tool is really a proof of concept to see what ftrace can currently do.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE and KPROBE CONFIG, sched:sched_process_fork tracepoint, and either the stub_execve() or do_execve() kernel function. You may already have these on recent kernels. And awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-a argc</dt> 
<dd>Maximum number of arguments to show. The default is 8, and the maximum allowed is 16. If execsnoop thinks it has truncated the argument list, an ellipsis &quot;[...]&quot; will be shown.</dd> 
<dt>-d seconds</dt> 
<dd>Duration to trace, in seconds. This also uses in-kernel buffering.</dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-r</dt> 
<dd>Include re-exec()s.</dd> 
<dt>-t</dt> 
<dd>Include timestamps in units of seconds.</dd> 
<dt>name</dt> 
<dd>Only show processes that match this name. Partials and regular expressions are allowed, as this is filtered in user space by awk.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all new processes and arguments (if possible):</dt> 
<dd># <b>execsnoop</b></dd> 
<dt>Trace all new process names containing the text &quot;http&quot;:</dt> 
<dd># <b>execsnoop http</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIMEs</dt> 
<dd>Time of the exec(), in seconds.</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>PPID</dt> 
<dd>Parent process ID, if this was able to be read. If it wasn't, 0 is printed.</dd> 
<dt>ARGS</dt> 
<dd>Command line arguments, if these were able to be read. If they aren't able to be read, &quot;[?]&quot; is printed (which would be due to a limitation in this tools implementation, since this is workaround for older kernels; if you need reliable argument tracing, use a different tracer). They will be truncated to the argc limit, and an ellipsis &quot;[...]&quot; may be printed if execsnoop is aware of the truncation.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This reads and processes exec() events in user space as they occur. Since the rate of exec() is expected to be low (&lt; 500/s), the overhead is expected to be small or negligible.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-top/">top</a>(1)</p>
