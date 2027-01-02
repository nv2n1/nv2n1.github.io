---
title: "funcgraph-perf(8)"
name: "funcgraph-perf"
section: "8"
letter: "f"
url: "/docs/linux/man/8-funcgraph-perf/"
description: "funcgraph – trace kernel function graph, showing child function calls and times. Uses Linux ftrace."
---

<p>funcgraph – trace kernel function graph, showing child function calls and times. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>funcgraph [-aCDhHPtT] [-m maxdepth] [-p PID] [-L TID] [-d secs] funcstring</code></pre><h2>DESCRIPTION</h2>
<p>This is an exploratory tool that shows the graph of child function calls for a given kernel function. This can cost moderate overhead to execute, and should only be used to understand kernel behavior before using other, lower overhead tools. This is a proof of concept using Linux ftrace capabilities on older kernels.</p>
<p>The output format is the same as the ftrace function graph trace format, described in the kernel source under Documentation/trace/ftrace.txt. Note that the output may be shuffled when different CPU buffers are read; check the CPU column for changes, or include timestamps (-t) and post sort.</p>
<p>The &quot;-d duration&quot; mode leaves the trace data in the kernel buffer, and only reads it at the end. If the trace data is large, beware of exhausting buffer space (/sys/kernel/debug/tracing/buffer_size_kb) and losing data.</p>
<p>Also beware of feedback loops: tracing tcp* functions over an ssh session, or writing ext4* functions to an ext4 file system. For the former, tcp trace data could be redirected to a file (as in the usage message). For the latter, trace to the screen or a different file system.</p>
<p>WARNING: This uses dynamic tracing of kernel functions, and could cause kernel panics or freezes. Test, and know what you are doing, before use. Also see the OVERHEAD section.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE CONFIG, which you may already have enabled and available on recent kernels.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd>All info. Same as -HPt. (But no -T, which isn't available in older kernels.)</dd> 
<dt>-C</dt> 
<dd>Function durations measure on-CPU time only (exclude sleep time).</dd> 
<dt>-d seconds</dt> 
<dd>Set the duration of tracing, in seconds. Trace output will be buffered and printed at the end. This also reduces overheads by buffering in-kernel, instead of printing events as they occur. <p>The ftrace buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size.</p> </dd> 
<dt>-D</dt> 
<dd>Do not show function duration times.</dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-H</dt> 
<dd>Print column headers.</dd> 
<dt>-m</dt> 
<dd>Max depth to trace functions. By default, unlimited (0). This feature is only available for newer Linux kernel versions.</dd> 
<dt>-p PID</dt> 
<dd>Only trace kernel functions when this process ID is on-CPU.</dd> 
<dt>-L TID</dt> 
<dd>Only trace kernel functions when this thread ID is on-CPU.</dd> 
<dt>-P</dt> 
<dd>Show process names and process IDs with every line of output.</dd> 
<dt>-t</dt> 
<dd>Show timestamps on every line of output.</dd> 
<dt>-T</dt> 
<dd>Tail mode: decorate function return lines with the name of the function. This option may not be available for older kernels.</dd> 
<dt>funcstring</dt> 
<dd>A function name to trace, which may include file glob style wildcards (&quot;*&quot;) at the beginning or ending of a string only. Eg, &quot;vfs*&quot; means match &quot;vfs&quot; followed by anything. Since the output is verbose, you probably only want to trace single functions, and not use wildcards.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace calls to do_nanosleep(), showing child functions and durations:</dt> 
<dd># <b>funcgraph do_nanosleep</b></dd> 
<dt>Same as above, but include column headers:</dt> 
<dd># <b>funcgraph -H do_nanosleep</b></dd> 
<dt>Same as above, but include timestamps and process names as well:</dt> 
<dd># <b>funcgraph -HtP do_nanosleep</b></dd> 
<dt>Trace all vfs_read() kernel function calls, and child functions, for PID 198 only:</dt> 
<dd># <b>funcgraph -p 198 vfs_read</b></dd> 
<dt>Trace all vfs_read() kernel function calls, and child functions, for 1 second then write to a file.</dt> 
<dd># <b>funcgraph -d 1 vfs_read &gt; out</b></dd>
</dl> <h2>FIELDS</h2>
<p>The output format depends on the kernel version, and headings can be printed using -H. The format is the same as the ftrace function trace format, described in the kernel source under Documentation/trace/ftrace.txt.</p>
<p>Typical fields are:</p>
<dl> 
<dt>TIME</dt> 
<dd>(Shown with -t.) Time of event, in seconds.</dd> 
<dt>CPU</dt> 
<dd>The CPU this event occurred on.</dd> 
<dt>TASK/PID</dt> 
<dd>(Shown with -P.) The process name (which could include dashes), a dash, and the process ID.</dd> 
<dt>DURATION</dt> 
<dd>Elapsed time during the function call, inclusive of children. This is also inclusive of sleep time, unless -C is used. The time is either displayed on the return of a function (&quot;}&quot;), or for a leaf function (no children), on the same line. <p>If the trace output begins with some returns that lack entries, their durations may not be trusted. This is usually only the case for the first dozen or so lines.</p> </dd> 
<dt>FUNCTION CALLS</dt> 
<dd>Entries and returns from kernel functions.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This tool causes moderate to high overheads. Use with caution for exploratory purposes, then switch to lower overhead techniques based on findings. It's expected that the kernel will run at least 50% slower while this tool is running -- even while no output is being generated. This is because ALL kernel functions are traced, and filtered based on the function of interest. When output is generated, it can generate many lines quickly depending on the traced event. Such data will cause performance overheads. This also works without buffering by default, printing function events as they happen (uses trace_pipe), context switching and consuming CPU to do so. If needed, you can try the &quot;-d secs&quot; option, which buffers events instead, reducing overhead. If you think the buffer option is losing events, try increasing the buffer size (buffer_size_kb).</p>
<p>It's a good idea to use funccount(8) first, which is lower overhead, to help you select which functions you may want to trace using funcgraph(8).</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection:</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>funccount(8), functrace(8), kprobe(8)</p>
