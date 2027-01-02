---
title: "tracefs_options(3)"
name: "tracefs_options"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_options/"
description: "tracefs_options – ftrace options, that can be controlled using tracefs library."
---

<p>tracefs_options – ftrace options, that can be controlled using tracefs library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
enum tracefs_option_id {
        TRACEFS_OPTION_INVALID,
        TRACEFS_OPTION_ANNOTATE,
        TRACEFS_OPTION_BIN,
        TRACEFS_OPTION_BLK_CGNAME,
        TRACEFS_OPTION_BLK_CGROUP,
        TRACEFS_OPTION_BLK_CLASSIC,
        TRACEFS_OPTION_BLOCK,
        TRACEFS_OPTION_CONTEXT_INFO,
        TRACEFS_OPTION_DISABLE_ON_FREE,
        TRACEFS_OPTION_DISPLAY_GRAPH,
        TRACEFS_OPTION_EVENT_FORK,
        TRACEFS_OPTION_FGRAPH_ABSTIME,
        TRACEFS_OPTION_FGRAPH_CPU,
        TRACEFS_OPTION_FGRAPH_DURATION,
        TRACEFS_OPTION_FGRAPH_IRQS,
        TRACEFS_OPTION_FGRAPH_OVERHEAD,
        TRACEFS_OPTION_FGRAPH_OVERRUN,
        TRACEFS_OPTION_FGRAPH_PROC,
        TRACEFS_OPTION_FGRAPH_TAIL,
        TRACEFS_OPTION_FUNC_STACKTRACE,
        TRACEFS_OPTION_FUNCTION_FORK,
        TRACEFS_OPTION_FUNCTION_TRACE,
        TRACEFS_OPTION_GRAPH_TIME,
        TRACEFS_OPTION_HEX,
        TRACEFS_OPTION_IRQ_INFO,
        TRACEFS_OPTION_LATENCY_FORMAT,
        TRACEFS_OPTION_MARKERS,
        TRACEFS_OPTION_OVERWRITE,
        TRACEFS_OPTION_PAUSE_ON_TRACE,
        TRACEFS_OPTION_PRINTK_MSG_ONLY,
        TRACEFS_OPTION_PRINT_PARENT,
        TRACEFS_OPTION_RAW,
        TRACEFS_OPTION_RECORD_CMD,
        TRACEFS_OPTION_RECORD_TGID,
        TRACEFS_OPTION_SLEEP_TIME,
        TRACEFS_OPTION_STACKTRACE,
        TRACEFS_OPTION_SYM_ADDR,
        TRACEFS_OPTION_SYM_OFFSET,
        TRACEFS_OPTION_SYM_USEROBJ,
        TRACEFS_OPTION_TRACE_PRINTK,
        TRACEFS_OPTION_USERSTACKTRACE,
        TRACEFS_OPTION_VERBOSE,
};</code></pre><h2>DESCRIPTION</h2>
<p>This enum contains all ftrace options, that can be manipulated using tracefs library. More detailed information about each option is available in Documentation/trace/ftrace.rst from the Linux kernel tree, in the trace_options section. Note that some ftrace options cannot be manipulated by this library, as they are intended for internal, debug purposes. These options control the tracers or the trace output. All options have two states - on and off, the default state is different for each of them.</p>
 <pre>Common options for all tracers:
        <b>TRACEFS_OPTION_INVALID</b> Not a valid ftrace option, used by the API to indicate an error.
        <b>TRACEFS_OPTION_ANNOTATE</b> Display when a new CPU buffer started.
        <b>TRACEFS_OPTION_BIN</b> Display the formats in raw binary.
        <b>TRACEFS_OPTION_CONTEXT_INFO</b> Show only the event data. Hides the comm, PID, timestamp, CPU, and other useful data.
        <b>TRACEFS_OPTION_BLOCK</b> When set, reading trace_pipe will not block when polled.
        <b>TRACEFS_OPTION_DISABLE_ON_FREE</b> When the free_buffer is closed, tracing will stop.
        <b>TRACEFS_OPTION_DISPLAY_GRAPH</b> When set, the latency tracers will use function graph tracing instead of function tracing.
        <b>TRACEFS_OPTION_EVENT_FORK</b> When set, tasks with PIDs listed in set_event_pid will have the PIDs of their children added to set_event_pid when those tasks fork.
        <b>TRACEFS_OPTION_FUNCTION_FORK</b> When set, tasks with PIDs listed in set_ftrace_pid will have the PIDs of their children added to set_ftrace_pid when those tasks fork.
        <b>TRACEFS_OPTION_FUNCTION_TRACE</b> When enabled, the latency tracers will trace functions.
        <b>TRACEFS_OPTION_HEX</b> Display numbers in a hexadecimal format.
        <b>TRACEFS_OPTION_IRQ_INFO</b> Display the interrupt, preempt count, need resched data.
        <b>TRACEFS_OPTION_LATENCY_FORMAT</b> Display additional information about the latency.
        <b>TRACEFS_OPTION_MARKERS</b> When set, the trace_marker is enabled - writable (only by root).
        <b>TRACEFS_OPTION_OVERWRITE</b> Controls what happens when the trace buffer is full. If set, the oldest events are discarded and overwritten. If disabled, then the newest events are discarded.
        <b>TRACEFS_OPTION_PAUSE_ON_TRACE</b> When set, opening the trace file for read, will pause writing to the ring buffer. When the file is closed, tracing will be enabled again.
        <b>TRACEFS_OPTION_PRINTK_MSG_ONLY</b> When set, trace_printk()s will only show the format and not their parameters.
        <b>TRACEFS_OPTION_PRINT_PARENT</b> On function traces, display the calling (parent) function as well as the function being traced.
        <b>TRACEFS_OPTION_RAW</b> Display raw numbers.
        <b>TRACEFS_OPTION_RECORD_CMD</b> Save a mapping with a pid and corresponding command.
        <b>TRACEFS_OPTION_RECORD_TGID</b> Save a mapping with a pid and corresponding Thread Group IDs.
        <b>TRACEFS_OPTION_STACKTRACE</b> Record a stack trace after any trace event.
        <b>TRACEFS_OPTION_SYM_ADDR</b> Display the function address as well as the function name.
        <b>TRACEFS_OPTION_SYM_OFFSET</b> Display not only the function name, but also the offset in the function.
        <b>TRACEFS_OPTION_SYM_USEROBJ</b> When <b>TRACEFS_OPTION_USERSTACKTRACE</b> is set, look up which object the address belongs to, and print the object and a relative address.
        <b>TRACEFS_OPTION_TRACE_PRINTK</b> Disable trace_printk() from writing into the buffer.
        <b>TRACEFS_OPTION_USERSTACKTRACE</b> Records a stack trace of the current user space thread after each trace event.
        <b>TRACEFS_OPTION_VERBOSE</b> When <b>TRACEFS_OPTION_LATENCY_FORMAT</b> is enabled, print more detailed information.
Options, specific to function tracer:
        <b>TRACEFS_OPTION_FUNC_STACKTRACE</b> Record a stack trace after every function.
Options, specific to function_graph tracer:
        <b>TRACEFS_OPTION_FGRAPH_ABSTIME</b> Display the timestamp at each line.
        <b>TRACEFS_OPTION_FGRAPH_CPU</b> Display the CPU number of the CPU where the trace occurred.
        <b>TRACEFS_OPTION_FGRAPH_DURATION</b> Display the duration of the amount of time at the end of each function, in microseconds.
        <b>TRACEFS_OPTION_FGRAPH_IRQS</b> Trace functions that happen inside an interrupt.
        <b>TRACEFS_OPTION_FGRAPH_OVERHEAD</b> Display a marker if a function takes longer than a certain amount of time.
        <b>TRACEFS_OPTION_FGRAPH_OVERRUN</b> Display &quot;overrun&quot; of the call graph, in the case of functions missed due to big callstack.
        <b>TRACEFS_OPTION_FGRAPH_PROC</b> Display the command of each process at every line.
        <b>TRACEFS_OPTION_FGRAPH_TAIL</b> Display the function name on its return.
        <b>TRACEFS_OPTION_SLEEP_TIME</b> Account time the task has been scheduled out as part of the function call.
        <b>TRACEFS_OPTION_GRAPH_TIME</b> Display the time to call nested functions, if function profiler is enabled.
Options, specific to blk tracer:
        <b>TRACEFS_OPTION_BLK_CGNAME</b>
        <b>TRACEFS_OPTION_BLK_CGROUP</b>
        <b>TRACEFS_OPTION_BLK_CLASSIC</b> Display a more minimalistic output.</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <i>Documentation/trace/ftrace.rst</i> from the Linux kernel tree.</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2021 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
<dl> 
<dt> 3.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
