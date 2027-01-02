---
title: "functrace-perf(8)"
name: "functrace-perf"
section: "8"
letter: "f"
url: "/docs/linux/man/8-functrace-perf/"
description: "functrace – trace kernel function calls matching specified wildcards. Uses Linux ftrace."
---

<p>functrace – trace kernel function calls matching specified wildcards. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>functrace [-hH] [-p PID] [-L TID] [-d secs] funcstring</code></pre><h2>DESCRIPTION</h2>
<p>This tool provides a quick way to capture the execution of kernel functions, showing basic details including as the process ID, timestamp, and calling function.</p>
<p>WARNING: This uses dynamic tracing of (what can be many) kernel functions, and could cause kernel panics or freezes. Test, and know what you are doing, before use.</p>
<p>Also beware of feedback loops: tracing tcp* functions over an ssh session, or writing ext4* functions to an ext4 file system. For the former, tcp trace data could be redirected to a file (as in the usage message). For the latter, trace to the screen or a different file system.</p>
<p>SEE ALSO: kprobe(8), which can dynamically trace a single function call or return, and examine CPU registers and return values.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE CONFIG, which you may already have enabled and available on recent kernels.</p> <h2>OPTIONS</h2>
<dl> 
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
<dt>funcstring</dt> 
<dd>A function name to trace, which may include file glob style wildcards (&quot;*&quot;) at the beginning or ending of a string only. Eg, &quot;vfs*&quot; means match &quot;vfs&quot; followed by anything.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace calls to do_nanosleep():</dt> 
<dd># <b>functrace do_nanosleep</b></dd> 
<dt>Trace calls to all kernel functions ending in &quot;*sleep&quot;:</dt> 
<dd># <b>functrace '*sleep'</b></dd> 
<dt>Trace all &quot;vfs*&quot; kernel function calls for PID 198:</dt> 
<dd># <b>functrace -p 198 'vfs*'</b></dd> 
<dt>Trace all &quot;tcp*&quot; kernel function calls, and output to a file until Ctrl-C:</dt> 
<dd># <b>functrace 'tcp*' &gt; out</b></dd> 
<dt>Trace all &quot;tcp*&quot; kernel function calls, output to a file, for 1 second (buffered):</dt> 
<dd># <b>functrace -d 1 'tcp*' &gt; out</b></dd>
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
<p>It's a good idea to use funccount(8) first, which is lower overhead, to help you select which functions you may want to trace using functrace(8).</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection:</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>funccount(8), kprobe(8)</p>
