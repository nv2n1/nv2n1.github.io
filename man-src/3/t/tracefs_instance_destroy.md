---
title: "tracefs_instance_destroy(3)"
name: "tracefs_instance_destroy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_instance_destroy/"
description: "tracefs_instance_create, tracefs_instance_destroy, tracefs_instance_alloc, tracefs_instance_free, tracefs_instance_is_new, tracefs_instances, tracefs_instance_clear, tracefs_instance_reset – Manage trace instances."
---

<p>tracefs_instance_create, tracefs_instance_destroy, tracefs_instance_alloc, tracefs_instance_free, tracefs_instance_is_new, tracefs_instances, tracefs_instance_clear, tracefs_instance_reset – Manage trace instances.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_instance *tracefs_instance_create(const char *name);
int tracefs_instance_destroy(struct tracefs_instance *instance);
struct tracefs_instance *tracefs_instance_alloc(const char *tracing_dir, const char *name);
void tracefs_instance_free(struct tracefs_instance *instance);
bool tracefs_instance_is_new(struct tracefs_instance *instance);
char **tracefs_instances(const char *regex);
void tracefs_instance_clear(struct tracefs_instance *instance);
void tracefs_instance_reset(struct tracefs_instance *instance);</code></pre><h2>DESCRIPTION</h2>
<p>This set of functions can be used to manage trace instances. A trace instance is a sub buffer used by the Linux tracing system. Given a unique name, the events enabled in an instance do not affect the main tracing system, nor other instances, as events enabled in the main tracing system or other instances do not affect the given instance.</p>
<p>The <b>tracefs_instance_create()</b> function allocates and initializes a new tracefs_instance structure and returns it. If the instance with <i>name</i> does not yet exist in the system, it will be created. The <i>name</i> could be NULL, then the new tracefs_instance structure is initialized for the top instance. Note that the top instance cannot be created in the system, if it does not exist.</p>
<p>The <b>tracefs_instance_destroy()</b> removes the instance from the system, but does not free the structure. <b>tracefs_instance_free()</b> must still be called on <i>instance</i>.</p>
<p>The <b>tracefs_instance_alloc()</b> function allocates a new tracefs_instance structure for existing trace instance. If the instance does not exist in the system, the function fails. The <i>tracing_dir</i> parameter points to the system trace directory. It can be NULL, then default system trace directory is used. This parameter is useful to allocate instances to trace directories, copied from another machine. The <i>name</i> is the name of the instance, or NULL for the top instance in the given <i>tracing_dir</i>.</p>
<p>The <b>tracefs_instance_free()</b> function frees the tracefs_instance structure, without removing the trace instance from the system.</p>
<p>The <b>tracefs_instance_is_new()</b> function checks if the given <i>instance</i> is newly created by <b>tracefs_instance_create()</b>, or it has been in the system before that.</p>
<p>The <b>tracefs_instances</b>() function returns a list of instances that exist in the system that match the regular expression <i>regex</i>. If <i>regex</i> is NULL, then it will match all instances that exist. The returned list must be freed with <b>tracefs_list_free</b>(3). Note, if no instances are found an empty list is returned and that too needs to be free with <b>tracefs_list_free</b>(3).</p>
<p>The <b>tracefs_instance_clear()</b> function clears the ring buffer of the given <i>instance</i> or the top level ring buffer if <i>instance</i> is NULL.</p>
<p>The <b>tracefs_instance_reset</b>() function resets the given <i>instance</i> to its default state.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_instance_create()</b> and <b>tracefs_instance_alloc()</b> functions return a pointer to a newly allocated tracefs_instance structure. It must be freed with <b>tracefs_instance_free()</b>.</p>
<p>The <b>tracefs_instance_destroy()</b> function returns 0 if it succeeds to remove the instance, otherwise it returns -1 if the instance does not exist or it fails to remove it.</p>
<p>The <b>tracefs_instance_is_new()</b> function returns true if the <b>tracefs_instance_create()</b> that allocated <i>instance</i> also created the trace instance in the system, or false if the trace instance already existed in the system when <i>instance</i> was allocated by <b>tracefs_instance_create()</b> or <b>tracefs_instance_alloc()</b>.</p>
<p>The <b>tracefs_instances()</b> returns a list of instance names that exist on the system. The list must be freed with <b>tracefs_list_free</b>(3). An empty list is returned if no instance exists that matches <i>regex</i>, and this needs to be freed with <b>tracefs_list_free</b>(3) as well. NULL is returned on error.</p>
<p>The <b>tracefs_instance_clear()</b> returns 0 if it successfully cleared the ring buffer, or -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
struct tracefs_instance *inst = tracefs_instance_create(&quot;foo&quot;);
        if (!inst) {
                /* Error creating a new trace instance */
                ...
        }
        ...
        if (tracefs_instance_is_new(inst))
                tracefs_instance_destroy(inst);
        tracefs_instance_free(inst);
...
struct tracefs_instance *inst = tracefs_instance_alloc(NULL, &quot;bar&quot;);
        if (!inst) {
                /* Error allocating 'bar' trace instance */
                ...
        }
        ...
        tracefs_instance_reset(inst);
        tracefs_instance_free(inst);</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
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
