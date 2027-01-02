---
title: "tracefs_cpu_snapshot_open(3)"
name: "tracefs_cpu_snapshot_open"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_cpu_snapshot_open/"
description: "tracefs_cpu_open, tracefs_cpu_close, tracefs_cpu_alloc_fd, tracefs_cpu_free_fd, tracefs_cpu_snapshot_open – Opening trace_pipe_raw data for reading"
---

<p>tracefs_cpu_open, tracefs_cpu_close, tracefs_cpu_alloc_fd, tracefs_cpu_free_fd, tracefs_cpu_snapshot_open – Opening trace_pipe_raw data for reading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_cpu *tracefs_cpu_open(struct tracefs_instance *instance,
                                     int cpu, bool nonblock);
void tracefs_cpu_close(struct tracefs_cpu *tcpu);
struct tracefs_cpu *tracefs_cpu_alloc_fd(int fd, int subbuf_size, bool nonblock);
void tracefs_cpu_free_fd(struct tracefs_cpu *tcpu);
struct tracefs_cpu *tracefs_cpu_snapshot_open(struct tracefs_instance *instance,
                                             int cpu, bool nonblock);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to open the raw data from the trace_pipe_raw files in the tracefs file system in oder to read them with the <b>tracefs_cpu_read</b>(3) functions.</p>
<p>The <b>tracefs_cpu_open()</b> creates a descriptor that can read the tracefs trace_pipe_raw file for a given <i>cpu</i> in a given <i>instance</i>. If <i>instance</i> is NULL than the toplevel trace_pipe_raw file is used.</p>
<p>The <b>tracefs_cpu_close()</b> closes all the file descriptors associated to the trace_pipe_raw opened by <b>tracefs_cpu_open()</b>.</p>
<p>The <b>tracefs_cpu_alloc_fd()</b> will create a tracefs_cpu descriptor from an existing file descriptor <i>fd</i>. This is useful to use when connecting to a socket or pipe where the other end is feeding raw tracing data in the same format as the trace_pipe_raw file would (like in guest to host tracing). The caller is responsible for determining the <i>subbuf_size</i> that will be used to break up the sub-buffers being read by the file descriptor. The <i>nonblock</i> is treated the same as the same parameter in <b>tracefs_cpu_open()</b>.</p>
<p>The <b>tracefs_cpu_free_fd()</b> is used to free the descriptor returned by <b>tracefs_cpu_alloc_fd()</b>. It does all the clean up that <b>tracefs_cpu_close()</b> performs, and that could also be used to free up the descriptor created by <b>tracefs_cpu_alloc_fd()</b> but will also close the file descriptor passed in. Note that <b>tracefs_cpu_free_fd()</b> should not be used on the descriptor returned by <b>tracefs_cpu_open()</b> as it will not close the file descriptor created by it.</p>
<p>The <b>tracefs_cpu_snapshot_open()</b> is similar to <b>tracefs_cpu_open()</b> except that it opens the snapshot buffer (see <b>tracefs_snapshot_snap</b>(3)). The snapshot buffer does not have a writer to it, it is only created by a snapshot action that swaps the current ring buffer with the snapshot buffer. The <i>nonblock</i>, when false, acts a little differently here too. Reads are not affected by the &quot;buffer_percent&quot; file. If the snapshot buffer is empty, it will block until a new snapshot happens.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_cpu_open()</b> and *tracefs_cpu_snapshot_open() both return a struct tracefs_cpu descriptor that can be used by the other functions or NULL on error.</p>
<p>The <b>tracefs_cpu_alloc_fd()</b> returns a struct tracefs_cpu descriptor that can be used by the <b>tracefs_cpu_read</b>(3) related functions, where the descriptor will be reading the passed in <i>fd</i> file descriptor.</p> <h2>EXAMPLE</h2>
<p>See <b>tracefs_cpu_read</b>(3) for an example.</p> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[2]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2022 Google, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
