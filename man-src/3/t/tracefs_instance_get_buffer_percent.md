---
title: "tracefs_instance_get_buffer_percent(3)"
name: "tracefs_instance_get_buffer_percent"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_instance_get_buffer_percent/"
description: "tracefs_instance_get_buffer_percent – Helper functions for working with tracing instances."
---

<p>tracefs_instance_get_name, tracefs_instance_get_trace_dir, tracefs_instances_walk, tracefs_instance_exists, tracefs_instance_get_buffer_size, tracefs_instance_set_buffer_size, tracefs_instance_get_buffer_percent, tracefs_instance_set_buffer_percent - Helper functions for working with tracing instances.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
const char *tracefs_instance_get_name(struct tracefs_instance *instance);
const char *tracefs_instance_get_trace_dir(struct tracefs_instance *instance);
int tracefs_instances_walk(int (*callback)(const char *, void *), void *context);
bool tracefs_instance_exists(const char *name);
size_t tracefs_instance_get_buffer_size(struct tracefs_instance *instance, int cpu);
int tracefs_instance_set_buffer_size(struct tracefs_instance *instance, size_t size, int cpu);
int tracefs_instance_get_buffer_percent(struct tracefs_instance *instance);
int tracefs_instance_set_buffer_percent(struct tracefs_instance *instance, int val);</code></pre><h2>DESCRIPTION</h2>
<p>Helper functions for working with trace instances.</p>
<p>The <b>tracefs_instance_get_name()</b> function returns the name of the given <i>instance</i>. Note that the top instance has no name, the function returns NULL for it.</p>
<p>The <b>tracefs_instance_get_trace_dir()</b> function returns the tracing directory, where the given <i>instance</i> is configured.</p>
<p>The <b>tracefs_instances_walk()</b> function walks through all configured tracing instances in the system and calls <i>callback</i> for each one of them. The <i>context</i> argument is passed to the <i>callback</i>, together with the instance name. If the <i>callback</i> returns non-zero, the iteration stops. Note, the <i>callback</i> is not called for the top top instance.</p>
<p>The <b>tracefs_instance_exists()</b> function checks if an instance with the given <i>name</i> exists in the system.</p>
<p>The <b>tracefs_instace_get_buffer_size()</b> returns the size of the ring buffer. If <i>cpu</i> is negative, it returns the total size of all the per CPU ring buffers, otherwise it returns the size of the per CPU ring buffer for <i>cpu</i>.</p>
<p>The <b>tracefs_instance_set_buffer_size()</b> function sets the size of the ring buffer. If <i>cpu</i> is negative, then it sets all the per CPU ring buffers to <i>size</i> (note the total size is the number of CPUs * <i>size</i>). If <i>cpu</i> is specified, then it only sets the size of the per CPU ring buffer.</p>
<p>The <b>tracefs_instance_set_buffer_percent()</b> sets the buffer percent value of the tracing ring buffer for <i>instance</i> or the top level buffer if <i>instance</i> is NULL. The buffer percent decides when readers on <b>tracefs_cpu_read</b>(3), <b>tracefs_cpu_buffered_read</b>(3), <b>tracefs_cpu_write</b>(3) and <b>tracefs_cpu_pipe</b>(3) will block when O_NONBLOCK is not set. The value of <i>val</i> must be between 0 and 100, where:</p>
 <pre>  0   - block until there’s any data in the ring buffer
  1   - block until 1% of the ring buffer sub-buffers are filled
  50  - block until 50% of the ring buffer sub-buffers are filled
  100 - block until the entire ring buffer is filled</pre> <p>Note, any number from 0 to 100 can be used where it is the percentage of the ring buffer that must be filled before a blocked reader will be notified that there’s data to be retrieved.</p>
<p>The <b>tracefs_instance_get_buffer_percent()</b> retrieves the current buffer percent setting of the tracing ring buffer for <i>instance</i> or the top level buffer if <i>instance</i> is NULL.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_instance_get_name()</b> returns a string or NULL in case of the top instance. The returned string must <i>not</i> be freed.</p>
<p>The <b>tracefs_instance_get_trace_dir()</b> returns a string or NULL in case of an error. The returned string must <i>not</i> be freed.</p>
<p>The <b>tracefs_instances_walk()</b> function returns 0, if all instances were iterated, 1 if the iteration was stopped by the <i>callback</i>, or -1 in case of an error.</p>
<p>The <b>tracefs_instance_exists()</b> returns true if an instance with the given <i>name</i> exists in the system or false otherwise.</p>
<p>The <b>tracefs_instance_get_buffer_size()</b> returns the size of the ring buffer depending on the <i>cpu</i> value passed in, or -1 on error.</p>
<p>The <b>tracefs_instance_set_buffer_size()</b> returns zero on success and -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
struct tracefs_instance *inst;
....
char *name = tracefs_instance_get_name(inst);
        if(name) {
                /* Got name of the instance */
        }
char *dir = tracefs_instance_get_trace_dir(inst);
        if(dir) {
                /* Got tracing directory of the instance */
        }
...
static int instance_walk(char *name, void *context)
{
        /* Got instance with name */
        return 0;
}
...
        if (tracefs_instances_walk(instance_walk, NULL) &lt; 0) {
                /* Error walking through the instances */
        }
...
        if (tracefs_instance_exists(&quot;foo&quot;)) {
                /* There is instance with name foo in the system */
        } else {
                /* There is no instance with name foo in the system */
        }</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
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
