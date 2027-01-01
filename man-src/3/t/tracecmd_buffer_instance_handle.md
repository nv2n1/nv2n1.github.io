---
title: "tracecmd_buffer_instance_handle(3)"
name: "tracecmd_buffer_instance_handle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracecmd_buffer_instance_handle/"
description: "tracecmd_buffer_instances, tracecmd_buffer_instance_name, tracecmd_buffer_instance_handle – Read tracing instances from a trace file."
---

<p>tracecmd_buffer_instances, tracecmd_buffer_instance_name, tracecmd_buffer_instance_handle – Read tracing instances from a trace file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
int tracecmd_buffer_instances(struct tracecmd_input *handle);
const char *tracecmd_buffer_instance_name(struct tracecmd_input *handle, int indx);
struct tracecmd_input *tracecmd_buffer_instance_handle(struct tracecmd_input *handle, int indx);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to get information and read tracing data from tracing instances stored in a trace file.</p>
<p>The <b>tracecmd_buffer_instances()</b> function gets the number of tracing instances recorded in a trace file. The top instance is not counted. The <i>handle</i> is a tracecmd_input handler returned by <b>tracecmd_open_head()</b>.</p>
<p>The <b>tracecmd_buffer_instance_name()</b> function gets the name of the tracing instance with given index <i>indx</i>, recorded in a trace file. The <i>indx</i> is a number in the interval [0 .. count-1], where count is the number returned by <b>tracecmd_buffer_instances()</b>. The <i>handle</i> is a tracecmd_input handler returned by <b>tracecmd_open_head()</b>.</p>
<p>The <b>tracecmd_buffer_instance_handle()</b> allocates and initializes a tracecmd_input handle, associated with trace instance with index <i>indx</i> from a trace file. The <i>handle</i> is a tracecmd_input handler returned by <b>tracecmd_open_head()</b>. The <i>indx</i> is a number in the interval [0 .. count-1], where count is the number returned by <b>tracecmd_buffer_instances()</b>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracecmd_buffer_instances()</b> function returns the number of tracing instances recorded in a trace file.</p>
<p>The <b>tracecmd_buffer_instance_name()</b> function returns a string, the name of a tracing instance, or NULL in case of an error The string must <b>not</b> be freed.</p>
<p>The <b>tracecmd_buffer_instance_handle()</b> function returns a pointer to newly allocated tracecmd_input handler or NULL in case if an error. The returned handler must be closed by <b>tracecmd_close()(3)</b></p> <h2>EXAMPLE</h2> <pre>#include &lt;trace-cmd.h&gt;
...
struct tracecmd_input *handle = tracecmd_open_head(&quot;trace.dat&quot;);
        if (!handle) {
                /* Failed to open trace.dat file */
        }
...
int num = tracecmd_buffer_instances(handle);
        while(num) {
                struct tracecmd_input *h;
                char *name;
                name = tracecmd_buffer_instance_name(handle, num);
                if (!name) {
                        /* Failed to get name of instance num */
                }
                h = tracecmd_buffer_instance_handle(handle, num);
                if (!h) {
                        /* Failed to initialize handler for instance num */
                }
                ...
                tracecmd_close(h);
                num--;
        }
...
        tracecmd_close(handle);</pre> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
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
