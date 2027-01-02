---
title: "tracefs_trace_pipe_stream(3)"
name: "tracefs_trace_pipe_stream"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_trace_pipe_stream/"
description: "tracefs_trace_pipe_stream, tracefs_trace_pipe_print, tracefs_trace_pipe_stop – redirect the stream of trace data to an output or stdout."
---

<p>tracefs_trace_pipe_stream, tracefs_trace_pipe_print, tracefs_trace_pipe_stop – redirect the stream of trace data to an output or stdout.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
ssize_t tracefs_trace_pipe_stream(int fd, struct tracefs_instance *instance, int flags);
ssize_t tracefs_trace_pipe_print(struct tracefs_instance *instance, int flags);
void tracefs_trace_pipe_stop(struct tracefs_instance *instance);</code></pre><h2>DESCRIPTION</h2>
<p>If NULL is passed as <i>instance</i>, the top trace instance is used.</p>
<p>The reading of the trace_pipe file can be stopped by calling <b>tracefs_trace_pipe_stop()</b> which could be placed in a signal handler in case the application wants to stop the reading, for example, with the user pressing Ctrl-C.</p>
<p>The <b>tracefs_trace_pipe_stream()</b> function redirects the stream of trace data to an output file. The &quot;splice&quot; system call is used to moves the data without copying between kernel address space and user address space. The <i>fd</i> is the file descriptor of the output file and <i>flags</i> is a bit mask of flags to be passed to the open system call of the trace_pipe file (see <b><a href="/docs/linux/man/2-open/">open</a>(2)</b>). If flags contain O_NONBLOCK, then that is also passed to the splice calls that may read the file to the output stream file descriptor. Note, O_RDONLY is or’d to the <i>flags</i> and only O_NONBLOCK is useful for this parameter.</p>
<p>The <b>tracefs_trace_pipe_print()</b> function is similar to <b>tracefs_trace_pipe_stream()</b>, but the stream of trace data is redirected to stdout.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_trace_pipe_stream()</b>, and <b>tracefs_trace_pipe_print()</b> functions return the number of bytes transfered if the operation is successful, or -1 in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;signal.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;tracefs.h&gt;
void stop(int sig)
{
        tracefs_trace_pipe_stop(NULL);
}
int main(int argc, char **argv)
{
        mode_t mode = S_IRUSR | S_IWUSR | S_IRGRP | S_IROTH;
        const char *filename;
        int fd;
        int ret;
        if (argc &lt; 2) {
                fprintf(stderr, &quot;usage: %s output_file\n&quot;, argv[0]);
                exit(-1);
        }
        filename = argv[1];
        fd = creat(filename, mode);
        if (fd &lt; 0) {
                perror(filename);
                exit(-1);
        }
        signal(SIGINT, stop);
        ret = tracefs_trace_pipe_stream(fd, NULL, SPLICE_F_NONBLOCK);
        close(fd);
        return ret;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), Documentation/trace/ftrace.rst from the Linux kernel tree</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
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
