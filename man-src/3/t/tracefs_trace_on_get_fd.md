---
title: "tracefs_trace_on_get_fd(3)"
name: "tracefs_trace_on_get_fd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_trace_on_get_fd/"
description: "tracefs_trace_is_on, tracefs_trace_on, tracefs_trace_off, tracefs_trace_on_get_fd, tracefs_trace_on_fd, tracefs_trace_off_fd – Functions to enable or disable tracing."
---

<p>tracefs_trace_is_on, tracefs_trace_on, tracefs_trace_off, tracefs_trace_on_get_fd, tracefs_trace_on_fd, tracefs_trace_off_fd – Functions to enable or disable tracing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_trace_is_on(struct tracefs_instance *instance);
int tracefs_trace_on(struct tracefs_instance *instance);
int tracefs_trace_off(struct tracefs_instance *instance);
int tracefs_trace_on_get_fd(struct tracefs_instance *instance);
int tracefs_trace_on_fd(int fd);
int tracefs_trace_off_fd(int fd);</code></pre><h2>DESCRIPTION</h2>
<p>This set of functions can be used to check, enable or disable writing to the ring buffer in the given trace instance. The tracing is enabled when writing to the ring buffer is enabled.</p>
<p>The <b>tracefs_trace_is_on()</b> function checks if tracing is enabled for the given <i>instance</i>. If <i>instance</i> is NULL, the top instance is used.</p>
<p>The <b>tracefs_trace_on()</b> and <b>tracefs_trace_off()</b> functions set the tracing in the <i>instance</i> to enable or disable state. If <i>instance</i> is NULL, the top instance is used.</p>
<p>The <b>tracefs_trace_on_get_fd()</b> function returns a file descriptor to the &quot;tracing_on&quot; file from the given <i>instance</i>. If <i>instance</i> is NULL, the top trace instance is used. The returned descriptor can be used for fast enabling or disabling the tracing of the instance.</p>
<p>The <b>tracefs_trace_on_fd()</b> and <b>tracefs_trace_off_fd()</b> functions set the tracing state to enable or disable using the given <i>fd</i>. This file descriptor must be opened for writing with <b>tracefs_trace_on_get_fd</b>(3) of the desired trace instance. These functions are faster than <b>tracefs_trace_on</b> and <b>tracefs_trace_off</b>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_trace_is_on()</b> function returns 0 if tracing is disable, 1 if it is enabled or -1 in case of an error.</p>
<p>The <b>tracefs_trace_on_get_fd()</b> function returns a file descriptor to &quot;tracing_on&quot; file for reading and writing, which must be closed wuth close(). In case of an error -1 is returned.</p>
<p>The <b>tracefs_trace_on()</b>, <b>tracefs_trace_off()</b>, <b>tracefs_trace_on_fd()</b> and <b>tracefs_trace_off_fd()</b> functions return -1 in case of an error or 0 otherwise.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
        int ret;
        ret = tracefs_trace_is_on(NULL);
        if (ret == 0) {
                /* Tracing is disabled in the top instance */
        } else if (ret == 1) {
                /* Tracing is enabled in the top instance */
        } else {
                /* Error getting tracing state of the top instance */
        }
        ...
        if (!tracefs_trace_on(NULL)) {
            /* Enabled tracing in the top instance */
            ...
            if (!tracefs_trace_off(NULL)) {
                /* Disabled tracing in the top instance */
            } else {
                /* Error disabling tracing in the top instance */
            }
        } else {
                /* Error enabling tracing in the top instance */
        }
        ...
        int fd = tracefs_trace_on_get_fd(NULL);
        if (fd &lt; 0) {
                /* Error opening tracing_on file */
        }
        ...
        if (!tracefs_trace_on_fd(fd)) {
            /* Enabled tracing in the top instance */
            ...
            if (!tracefs_trace_off_fd(fd)) {
                /* Disabled tracing in the top instance */
            } else {
                /* Error disabling tracing in the top instance */
            }
        } else {
                /* Error enabling tracing in the top instance */
        }
        ...
        close(fd);</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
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
