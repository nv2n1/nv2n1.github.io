---
title: "tracefs_binary_write(3)"
name: "tracefs_binary_write"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_binary_write/"
description: "tracefs_binary_init, tracefs_binary_close, tracefs_binary_write – Open, close and write binary data in the trace buffer."
---

<p>tracefs_binary_init, tracefs_binary_close, tracefs_binary_write – Open, close and write binary data in the trace buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_binary_init(struct tracefs_instance *instance);
int tracefs_binary_write(struct tracefs_instance *instance, void *data, int len);
void tracefs_binary_close(struct tracefs_instance *instance);</code></pre><h2>DESCRIPTION</h2>
<p>Set of functions to write binary data in the trace buffer. See Documentation/trace/ftrace.rst from the Linux kernel tree for more information about writing data from user space in the trace buffer. All these APIs have <i>instance</i> as a first argument. If NULL is passed as <i>instance</i>, the top trace instance is used.</p>
<p>The <b>tracefs_binary_init()</b> function initializes the library for writing into the trace buffer of the selected <i>instance</i>. It is not mandatory to call this API before writing data, the <b>tracefs_binary_write()</b> will call it automatically, if the library is not yet initialized. But calling <b>tracefs_binary_init()</b> in advance will speed up the writing.</p>
<p>The <b>tracefs_binary_write()</b> function writes a binary data in the trace buffer of the selected <i>instance</i>. The <i>data</i> points to the data with length <i>len</i>, that is going to be written in the trace buffer.</p>
<p>The <b>tracefs_binary_close()</b> function closes the resources, used by the library for writing in the trace buffer of the selected instance.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_binary_init()</b>, and <b>tracefs_binary_write()</b> functions return 0 if the operation is successful, or -1 in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
if (tracefs_binary_init(NULL) &lt; 0) {
 /* Failed to initialize the library for writing in the trace buffer of the top trace instance */
}
unsigned int data = 0xdeadbeef;
        if (tracefs_binary_write(NULL, &amp;data, sizeof(data)) &lt; 0) {
                /* Failed to write in the trace buffer */
        }
tracefs_binary_close();</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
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
