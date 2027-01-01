---
title: "tracecmd_set_private(3)"
name: "tracecmd_set_private"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracecmd_set_private/"
description: "tracecmd_open, tracecmd_open_fd, tracecmd_open_head, tracecmd_init_data, tracecmd_close, tracecmd_set_private, tracecmd_get_private – Open and close a trace file."
---

<p>tracecmd_open, tracecmd_open_fd, tracecmd_open_head, tracecmd_init_data, tracecmd_close, tracecmd_set_private, tracecmd_get_private – Open and close a trace file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
struct tracecmd_input *tracecmd_open(const char *file, int flags);
struct tracecmd_input *tracecmd_open_fd(int fd, int flags);
struct tracecmd_input *tracecmd_open_head(const char *file, int flags);
int tracecmd_init_data(struct tracecmd_input *handle);
void tracecmd_close(struct tracecmd_input *handle);
void tracecmd_set_private(struct tracecmd_input *handle, void *data);
void *tracecmd_get_private(struct tracecmd_input *handle);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to open and close a trace file recorded by <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</b> and containing tracing information from ftrace, the official Linux kernel tracer. The opened file is represented by a <i>tracecmd_input</i> structure, all other library APIs that work with the file require a pointer to the structure. The APIs for opening a trace file have a <i>flag</i> input parameter, which controls how the file will be opened and parsed. The <i>flag</i> is a combination of these options:</p>
 <pre>TRACECMD_FL_LOAD_NO_PLUGINS - Do not load any plugins
TRACECMD_FL_LOAD_NO_SYSTEM_PLUGINS - Do not load system wide plugins, load only &quot;local only&quot;
                                       plugins from user's home directory.</pre> <p>The <b>tracecmd_open()</b> function opens a given trace <i>file</i>, parses the metadata headers from the file, allocates and initializes а <i>tracecmd_input</i> handler structure representing the file. It also initializes the handler for reading trace data from the file. The returned handler is ready to be used with <i>tracecmd_read_</i> APIs.</p>
<p>The <b>tracecmd_open_fd()</b> function does the same as <b>tracecmd_open()</b>, but works with a file descriptor to a trace file, opened for reading.</p>
<p>The <b>tracecmd_open_head()</b> function is the same as <b>tracecmd_open()</b>, but does not initialize the handler for reading trace data. It reads and parses the metadata headers only. The <b>tracecmd_init_data()</b> should be used before using the <i>tracecmd_read_</i> APIs.</p>
<p>The <b>tracecmd_init_data()</b> function initializes a <i>handle</i>, allocated with <b>tracecmd_open_head()</b>, for reading trace data from the file associated with it. This API must be called before any of the <i>tracecmd_read_</i> APIs.</p>
<p>The <b>tracecmd_close()</b> function frees a <i>handle</i>, pointer to tracecmd_input structure, previously allocated with <b>tracecmd_open()</b>, <b>tracecmd_open_fd()</b> or <b>tracecmd_open_head()</b> APIs.</p>
<p>The <b>tracecmd_set_private()</b> function allows to add specific <i>data</i> to the <i>handle</i> that can be retrieved later.</p>
<p>The <b>tracecmd_get_private()</b> function will retrieve the <i>data</i> set by <b>tracecmd_set_private()</b> for the given <i>handle</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracecmd_open()</b>, <b>tracecmd_open_fd()</b> and <b>tracecmd_open_head()</b> functions return a pointer to tracecmd_input structure or NULL in case of an error. The returned structure must be free with <b>tracecmd_close()</b>. Note that if <b>tracecmd_open_fd()</b> is used to allocate a tracecmd_input handler, when <b>tracecmd_close()</b> is called to close it, that fd will be closed also.</p>
<p>The <b>tracecmd_init_data()</b> function returns -1 in case of an error or 0 otherwise.</p>
<p>The <b>tracecmd_get_private()</b> returns the <i>data</i> set by <b>tracecmd_set_private()</b>.</p> <h2>EXAMPLE</h2> <pre>The are two different use patterns for opening and reading trace data from
a trace file, which can be used depending on the use case.
1. Open and initialise the trace file in а single step:
#include &lt;stdlib.h&gt;
#include &lt;trace-cmd.h&gt;
static int print_events(struct tracecmd_input *handle, struct tep_record *record, int cpu, void *data)
{
        static struct trace_seq seq;
        struct tep_handle *tep = tracecmd_get_tep(handle);
        const char *file = tracecmd_get_private(handle);
        if (!seq.buffer)
                trace_seq_init(&amp;seq);
        trace_seq_reset(&amp;seq);
        trace_seq_printf(&amp;seq, &quot;%s: &quot;, file);
        tep_print_event(tep, &amp;seq, record, &quot;%6.1000d [%03d] %s-%d %s: %s\n&quot;,
                        TEP_PRINT_TIME, TEP_PRINT_CPU, TEP_PRINT_COMM, TEP_PRINT_PID,
                        TEP_PRINT_NAME, TEP_PRINT_INFO);
        trace_seq_terminate(&amp;seq);
        trace_seq_do_printf(&amp;seq);
        return 0;
}
int main(int argc, char **argv)
{
        struct tracecmd_input *handle;
        if (argc &lt; 2) {
                printf(&quot;usage: %s trace.dat\n&quot;, argv[0]);
                exit(-1);
        }
        handle = tracecmd_open(argv[i], 0);
        if (!handle)
                exit(-1);
        tracecmd_set_private(handles[nr_handles], argv[i]);
        tracecmd_iterate_events(handles, NULL, 0, print_events, NULL);
        tracecmd_close(handle);
}
2. Open and initialise the trace file in two steps. This allows to perform
some processing based on metadata, read from the file, before initialising
the trace data for reading. Example for such use case is when opening multiple
trace files recorded in a same trace session. In that case timestamps of all
trace events must be adjusted based on the information from  the file's metadata
and before reading the trace data.
#include &lt;trace-cmd.h&gt;
...
struct tracecmd_input *handle = tracecmd_open_head(&quot;trace.dat&quot;);
        if (!handle) {
                /* Failed to open trace.dat file */
        }
...
        /* do some processing, before initialising the trace data for reading */
...
        if (tracecmd_init_data(handle) &lt; 0) {
                /* Failed to initialize hadle for reading the trace data */
        }
...
        /* Read tracing data from the file, using the handle */
...
        tracecmd_close(handle);
...</pre> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracecmd</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtracefs(3)</b>, <b>libtraceevent(3)</b>, <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</b> <b><a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</b></p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracecmd is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2020 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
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
