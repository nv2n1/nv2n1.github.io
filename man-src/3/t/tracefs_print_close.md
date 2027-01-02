---
title: "tracefs_print_close(3)"
name: "tracefs_print_close"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_print_close/"
description: "tracefs_print_init, tracefs_print_close, tracefs_printf, tracefs_vprintf – Open, close and write formated strings in the trace buffer."
---

<p>tracefs_print_init, tracefs_print_close, tracefs_printf, tracefs_vprintf – Open, close and write formated strings in the trace buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_print_init(struct tracefs_instance *instance);
int tracefs_printf(struct tracefs_instance *instance, const char *fmt, ...);
int tracefs_vprintf(struct tracefs_instance *instance, const char *fmt, va_list ap);
void tracefs_print_close(struct tracefs_instance *instance);</code></pre><h2>DESCRIPTION</h2>
<p>Set of functions to write formated strings in the trace buffer. See Documentation/trace/ftrace.rst from the Linux kernel tree for more information about writing data from user space in the trace buffer. All these APIs have <i>instance</i> as a first argument. If NULL is passed as <i>instance</i>, the top trace instance is used.</p>
<p>The <b>tracefs_print_init()</b> function initializes the library for writing into the trace buffer of the selected <i>instance</i>. It is not mandatory to call this API before writing strings, any of the printf APIs will call it automatically, if the library is not yet initialized. But calling <b>tracefs_print_init()</b> in advance will speed up the writing.</p>
<p>The <b>tracefs_printf()</b> function writes a formatted string in the trace buffer of the selected <i>instance</i>. The <i>fmt</i> argument is a string in printf format, followed by variable arguments <i>...</i>.</p>
<p>The <b>tracefs_vprintf()</b> function writes a formatted string in the trace buffer of the selected <i>instance</i>. The <i>fmt</i> argument is a string in printf format, followed by list <i>ap</i> of arguments.</p>
<p>The <b>tracefs_print_close()</b> function closes the resources, used by the library for writing in the trace buffer of the selected instance.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_print_init()</b>, <b>tracefs_printf()</b>, and <b>tracefs_vprintf()</b> functions return 0 if the operation is successful, or -1 in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
if (tracefs_print_init(NULL) &lt; 0) {
 /* Failed to initialize the library for writing in the trace buffer of the top trace instance */
}
void foo_print(char *format, ...)
{
        va_list ap;
        va_start(ap, format);
        if (tracefs_vprintf(NULL, format, ap) &lt; 0) {
                /* Failed to print in the trace buffer */
        }
        va_end(ap);
}
void foo_print_string(char *message)
{
        if (tracefs_printf(NULL, &quot;Message from user space: %s&quot;, message) &lt; 0) {
                /* Failed to print in the trace buffer */
        }
}
tracefs_print_close();</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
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
