---
title: "funcslower-perf(8)"
name: "funcslower-perf"
section: "8"
letter: "f"
url: "/docs/linux/man/8-funcslower-perf/"
description: "funcslower – trace kernel functions slower than a threshold (microseconds). Uses Linux ftrace."
---

<p>funcslower – trace kernel functions slower than a threshold (microseconds). Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>funcslower [-aChHPt] [-p PID] [-L TID] [-d secs] funcstring latency_us</code></pre><h2>DESCRIPTION</h2>
<p>This uses the Linux ftrace function graph profiler to time kernel functions and filter them based on a latency threshold. Latency outliers can be studied this way, confirming their presence, duration, and rate. This tool is a proof of concept using Linux ftrace capabilities on older kernels.</p>
<p>The output format is based on the ftrace function graph trace format, described in the kernel source under Documentation/trace/ftrace.txt. Use the -H option to print column headings. Note that the output may be shuffled when different CPU buffers are read; check the CPU column for changes, or include timestamps (-t) and post sort.</p>
<p>WARNING: This uses dynamic tracing of kernel functions, and could cause kernel panics or freezes. Test, and know what you are doing, before use.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE function graph, which you may already have enabled and available on recent kernels. And awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd>All info. Same as -HPt.</dd> 
<dt>-C</dt> 
<dd>Function durations measure on-CPU time only (exclude sleep time).</dd> 
<dt>-d seconds</dt> 
<dd>Set the duration of tracing, in seconds. Trace output will be buffered and printed at the end. This also reduces overheads by buffering in-kernel, instead of printing events as they occur. <p>The ftrace buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size.</p> </dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-H</dt> 
<dd>Print column headers.</dd> 
<dt>-p PID</dt> 
<dd>Only trace kernel functions when this process ID is on-CPU.</dd> 
<dt>-L TID</dt> 
<dd>Only trace kernel functions when this thread ID is on-CPU.</dd> 
<dt>-P</dt> 
<dd>Show process names and process IDs with every line of output.</dd> 
<dt>-t</dt> 
<dd>Show timestamps on every line of output.</dd> 
<dt>funcstring</dt> 
<dd>A function name to trace, which may include file glob style wildcards (&quot;*&quot;) at the beginning or ending of a string only. Eg, &quot;vfs*&quot; means match &quot;vfs&quot; followed by anything. Since the output is verbose, you probably only want to trace single functions, and not use wildcards.</dd> 
<dt>latency_us</dt> 
<dd>Minimum function duration to trace, in units of microseconds. This is filtered in-kernel.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace calls to vfs_read(), showing events slower than 10 ms:</dt> 
<dd># <b>funcslower vfs_read 10000</b></dd> 
<dt>Same as above, but include column headers, event timestamps, and process names:</dt> 
<dd># <b>funcslower -HPt vfs_read 10000</b></dd> 
<dt>Trace slow vfs_read()s for PID 198 only:</dt> 
<dd># <b>funcslower -p 198 vfs_read 10000</b></dd>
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
<dd>Elapsed time during the function call, inclusive of children. This is also inclusive of sleep time, unless -C is used.</dd> 
<dt>FUNCTION CALLS</dt> 
<dd>Kernel function returns.</dd>
</dl> <h2>OVERHEAD</h2>
<p>OVERHEADS: Timing and filtering is performed in-kernel context, costing lower overheads than post-processing in user space. If you trace frequent events (eg, pick a common function and a low threshold), you might want to try the &quot;-d secs&quot; option, which buffers events in-kernel instead of printing them live.</p>
<p>It's a good idea to start with a high threshold (eg, &quot;100000&quot; for 100 ms) then to decrease it. If you start low instead, you may start printing too many events.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection:</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>funccount(8), functrace(8), funcgraph(8), kprobe(8)</p>
