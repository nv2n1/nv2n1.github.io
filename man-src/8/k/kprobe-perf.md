---
title: "kprobe-perf(8)"
name: "kprobe-perf"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kprobe-perf/"
description: "kprobe – trace a given kprobe definition. Kernel dynamic tracing. Uses Linux ftrace."
---

<p>kprobe – trace a given kprobe definition. Kernel dynamic tracing. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>kprobe [-FhHsv] [-d secs] [-p PID] [-L TID] kprobe_definition [filter]</code></pre><h2>DESCRIPTION</h2>
<p>This will create, trace, then destroy a given kprobe definition. See Documentation/trace/kprobetrace.txt in the Linux kernel source for the syntax of a kprobe definition, and &quot;kprobe -h&quot; for examples. With this tool, the probe alias is optional (it will become to kprobe:&lt;funcname&gt; if not specified).</p>
<p>WARNING: This uses dynamic tracing of kernel functions, and could cause kernel panics or freezes, depending on the function traced. Test in a lab environment, and know what you are doing, before use.</p>
<p>Also beware of feedback loops: tracing tcp functions over an ssh session, or writing ext4 functions to an ext4 file system. For the former, tcp trace data could be redirected to a file (as in the usage message). For the latter, trace to the screen or a different file system.</p>
<p>SEE ALSO: functrace(8), which can perform basic tracing (event only) of multiple kernel functions using wildcards.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE and KPROBES CONFIG, which you may already have enabled and available on recent kernels.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-F</dt> 
<dd>Force. Trace despite warnings. By default the specified kernel function must exist in the available_filter_functions file. This option overrides this check. This might expose you to more unsafe functions, which could cause kernel panics or freezes when traced.</dd> 
<dt>-d seconds</dt> 
<dd>Set the duration of tracing, in seconds. Trace output will be buffered and printed at the end. This also reduces overheads by buffering in-kernel, instead of printing events as they occur. <p>The ftrace buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size.</p> </dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-H</dt> 
<dd>Print column headers.</dd> 
<dt>-s</dt> 
<dd>Print kernel stack traces after each event.</dd> 
<dt>-v</dt> 
<dd>Show the kprobe format file only (do not trace), identifying possible variables for use in a custom filter.</dd> 
<dt>-p PID</dt> 
<dd>Only trace kernel functions when this process ID is on-CPU.</dd> 
<dt>-L TID</dt> 
<dd>Only trace kernel functions when this thread ID is on-CPU.</dd> 
<dt>kprobe_definition</dt> 
<dd>A full kprobe definition, as documented by Documentation/trace/kprobetrace.txt in the Linux kernel source. Note that the probe alias name is optional with kprobe(8), and if not specified, the tracepoint will become kprobe:&lt;funcname&gt;. See the EXAMPLES section.</dd> 
<dt>filter</dt> 
<dd>An ftrace filter definition.</dd>
</dl> <h2>EXAMPLES</h2>
<p>These examples may need modification to match your kernel version's function names and platform's register usage. If using platform specific registers becomes too painful in practice, consider a kernel debuginfo-based tracer, which can trace variables names instead. For example, perf_events.</p>
<dl> 
<dt>Trace do_sys_open() entry:</dt> 
<dd># <b>kprobe p:do_sys_open</b></dd> 
<dt>Trace do_sys_open() return:</dt> 
<dd># <b>kprobe r:do_sys_open</b></dd> 
<dt>Trace do_sys_open() return value:</dt> 
<dd># <b>kprobe 'r:do_sys_open $retval'</b></dd> 
<dt>Trace do_sys_open() return value, with a custom probe alias &quot;myopen&quot;:</dt> 
<dd># <b>kprobe 'r:myopen do_sys_open $retval'</b></dd> 
<dt>Trace do_sys_open() file mode:</dt> 
<dd># <b>kprobe 'p:myopen do_sys_open mode=%cx:u16'</b></dd> 
<dt>Trace do_sys_open() file mode for PID 81:</dt> 
<dd># <b>kprobe -p 81 'p:myopen do_sys_open mode=%cx:u16'</b></dd> 
<dt>Trace do_sys_open() with filename string:</dt> 
<dd># <b>kprobe 'p:myopen do_sys_open filename=+0(%si):string'</b></dd> 
<dt>Trace do_sys_open() for filenames ending in &quot;stat&quot;:</dt> 
<dd># <b>kprobe 'p:myopen do_sys_open fn=+0(%si):string' 'fn ~ &quot;*stat&quot; '</b></dd> 
<dt>Trace tcp_retransmit_skb() and show kernel stack traces, showing the path that led to it (can help explain why):</dt> 
<dd># <b>kprobe -s 'p:myprobe tcp_retransmit_skb'</b></dd>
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
<p>It's a good idea to use funccount(8) first, which is lower overhead, to help you select which functions you may want to trace using kprobe(8).</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection:</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>functrace(8), funccount(8)</p>
