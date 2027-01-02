---
title: "tpoint-perf(8)"
name: "tpoint-perf"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpoint-perf/"
description: "tpoint – trace a given tracepoint. Static tracing. Uses Linux ftrace."
---

<p>tpoint – trace a given tracepoint. Static tracing. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<p>tpoint [-hHsv] [-d secs] [-p PID] [-L TID] tracepoint [filter]</p><p>tpoint -l</p><h2>DESCRIPTION</h2>
<p>This will enable a given tracepoint, print events, then disable the tracepoint when the program ends. This is like a simple version of the &quot;perf&quot; command for printing live tracepoint events only. Wildcards are currently not supported. If for any reason tpoint(8) is insufficient, use the more powerful perf command for tracing tracepoints instead.</p>
<p>Beware of feedback loops: tracing tcp functions over an ssh session, or writing ext4 events to an ext4 file system. For the former, tcp trace data could be redirected to a file (as in the usage message). For the latter, trace to the screen or a different file system.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE CONFIG and tracepoints, which you may already have enabled and available on recent kernels.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d seconds</dt> 
<dd>Set the duration of tracing, in seconds. Trace output will be buffered and printed at the end. This also reduces overheads by buffering in-kernel, instead of printing events as they occur. <p>The ftrace buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size.</p> </dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-H</dt> 
<dd>Print column headers.</dd> 
<dt>-l</dt> 
<dd>List tracepoints only.</dd> 
<dt>-s</dt> 
<dd>Print kernel stack traces after each event.</dd> 
<dt>-v</dt> 
<dd>Show the tpoint format file only (do not trace), identifying possible variables for use in a custom filter.</dd> 
<dt>-p PID</dt> 
<dd>Only trace kernel functions when this process ID is on-CPU.</dd> 
<dt>-L TID</dt> 
<dd>Only trace kernel functions when this thread ID is on-CPU.</dd> 
<dt>tracepoint</dt> 
<dd>A tracepoint name. Eg, block:block_rq_issue. See the EXAMPLES section.</dd> 
<dt>filter</dt> 
<dd>An ftrace filter definition.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>List tracepoints containing &quot;open&quot;:</dt> 
<dd># <b>tpoint -l | grep open</b></dd> 
<dt>Trace open() syscall entry:</dt> 
<dd># <b>tpoint syscalls:sys_enter_open</b></dd> 
<dt>Trace open() syscall entry, showing column headers:</dt> 
<dd># <b>tpoint -H syscalls:sys_enter_open</b></dd> 
<dt>Trace block I/O issue:</dt> 
<dd># <b>tpoint block:block_rq_issue</b></dd> 
<dt>Trace block I/O issue with stack traces:</dt> 
<dd># <b>tpoint -s block:block_rq_issue</b></dd>
</dl> <h2>FIELDS</h2>
<p>The output format depends on the kernel version, and headings can be printed using -H. The format is the same as the ftrace function trace format, described in the kernel source under Documentation/trace/ftrace.txt.</p>
<p>Typical fields are:</p>
<dl> 
<dt>TASK-PID</dt> 
<dd>The process name (which could include dashes), a dash, and the process ID.</dd> 
<dt>CPU#</dt> 
<dd>The CPU ID, in brackets.</dd> 
<dt>||||</dt> 
<dd>Kernel state flags. For example, on Linux 3.16 these are for irqs-off, need-resched, hardirq/softirq, and preempt-depth.</dd> 
<dt>TIMESTAMP</dt> 
<dd>Time of event, in seconds.</dd> 
<dt>FUNCTION</dt> 
<dd>Kernel function name.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This can generate a lot of trace data quickly, depending on the frequency of the traced events. Such data will cause performance overheads. This also works without buffering by default, printing function events as they happen (uses trace_pipe), context switching and consuming CPU to do so. If needed, you can try the &quot;-d secs&quot; option, which buffers events instead, reducing overhead. If you think the buffer option is losing events, try increasing the buffer size (buffer_size_kb).</p>
<p>Before using tpoint(8), you can use perf_events to count the rate of events for the tracepoint of interest, to gauge overhead. For example:</p>
<p><b>perf stat -e block:block_rq_issue -a sleep 5</b></p>
<p>That counts the occurrences of the block:block_rq_issue tracepoint for 5 seconds.</p>
<p>Also consider using perf_events, which manages buffers differently and more efficiently, for higher frequency applications.</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection:</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>functrace(8), funccount(8), <a href="/docs/linux/man/1-perf/">perf</a>(1)</p>
