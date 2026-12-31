---

title: "trace-cmd-show(1)"
name: "trace-cmd-show"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-show/"
description: "trace-cmd-show – show the contents of the Ftrace Linux kernel tracing buffer."
---

<p>trace-cmd-show – show the contents of the Ftrace Linux kernel tracing buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd show [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) show displays the contents of one of the Ftrace Linux kernel tracing files: trace, snapshot, or trace_pipe. It is basically the equivalent of doing:</p>
 <pre>cat /sys/kernel/debug/tracing/trace</pre> <h2>OPTIONS</h2>
<p><b>-p</b></p>
<p>Instead of displaying the contents of the &quot;trace&quot; file, use the &quot;trace_pipe&quot; file. The difference between the two is that the &quot;trace&quot; file is static. That is, if tracing is stopped, the &quot;trace&quot; file will show the same contents each time.</p> <pre>The &quot;trace_pipe&quot; file is a consuming read, where a read of the file
will consume the output of what was read and it will not read the
same thing a second time even if tracing is stopped. This file
als will block. If no data is available, trace-cmd show will stop
and wait for data to appear.</pre> <p><b>-s</b></p>
<p>Instead of reading the &quot;trace&quot; file, read the snapshot file. The snapshot is made by an application writing into it and the kernel will perform as swap between the currently active buffer and the current snapshot buffer. If no more swaps are made, the snapshot will remain static. This is not a consuming read.</p>
<p><b>-c</b> <i>cpu</i></p>
<p>Read only the trace file for a specified CPU.</p>
<p><b>-f</b></p>
<p>Display the full path name of the file that is being displayed.</p>
<p><b>-B</b> <i>buf</i></p>
<p>If a buffer instance was created, then the <b>-B</b> option will access the files associated with the given buffer.</p>
<p><b>--tracing_on</b></p>
<p>Show if tracing is on for the given instance.</p>
<p><b>--current_tracer</b></p>
<p>Show what the current tracer is.</p>
<p><b>--buffer_size</b></p>
<p>Show the current buffer size (per-cpu)</p>
<p><b>--buffer_total_size</b></p>
<p>Show the total size of all buffers.</p>
<p><b>--buffer_subbuf_size</b></p>
<p>Show the size in kilobytes of the sub-buffers of the ring buffer. The ring buffer is broken up into equal size sub-buffers were an event can only be as big as the sub-buffer data section (the size minus its meta data).</p>
<p><b>--buffer_percent</b></p>
<p>Show the percentage the buffer must be filled before a reader that is blocked on the trace_pipe_raw file will be woken up.</p> <pre>0       : wake up immediately on any new data
1 - 99  : wake up on this percentage of the sub-buffers being full
100     : wake up after the buffer is full and the writer is on the last sub-buffer</pre> <p><b>--ftrace_filter</b></p>
<p>Show what function filters are set.</p>
<p><b>--ftrace_notrace</b></p>
<p>Show what function disabled filters are set.</p>
<p><b>--ftrace_pid</b></p>
<p>Show the PIDs the function tracer is limited to (if any).</p>
<p><b>--graph_function</b></p>
<p>Show the functions that will be graphed.</p>
<p><b>--graph_notrace</b></p>
<p>Show the functions that will not be graphed.</p>
<p><b>--hist</b> <i>[system:]event</i></p>
<p>Show the content of a histogram &quot;hist&quot; file for a given event</p>
<p><b>--trigger</b> <i>[system:]event</i></p>
<p>Show the content of the &quot;trigger&quot; file for a given event</p>
<p><b>--cpumask</b></p>
<p>Show the mask of CPUs that tracing will trace.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
