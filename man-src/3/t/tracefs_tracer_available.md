---
title: "tracefs_tracer_available(3)"
name: "tracefs_tracer_available"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_tracer_available/"
description: "tracefs_tracers, tracefs_tracer_available, tracefs_get_clock, tracefs_list_free, tracefs_list_add, tracefs_list_size – Helper functions for working with trace file system."
---

<p>tracefs_tracers, tracefs_tracer_available, tracefs_get_clock, tracefs_list_free, tracefs_list_add, tracefs_list_size – Helper functions for working with trace file system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
char **tracefs_tracers(const char *tracing_dir);
bool tracefs_tracer_available(const char *tracing_dir, const char *tracer);
char *tracefs_get_clock(struct tracefs_instance *instance);
void tracefs_list_free(char **list);
char **tracefs_list_add(char *list, const char *string);
int *tracefs_list_size(char **list);</code></pre><h2>DESCRIPTION</h2>
<p>Various useful functions for working with trace file system.</p>
<p>The <b>tracefs_tracers()</b> function returns array of strings with the names of supported tracer plugins, located in the given <i>tracing_dir</i> directory. This could be NULL or the location of the tracefs mount point for the trace systems of the local machine, or it may be a path to a copy of the tracefs directory from another machine. The last entry in the array as a NULL pointer. The array must be freed with <b>tracefs_list_free()</b> API.</p>
<p>The <b>tracefs_tracer_available()</b> returns true if the <i>tracer</i> is available in the given <i>tracing_dir_director</i>, and false otherwise.</p>
<p>The <b>tracefs_get_clock()</b> function returns name of the current trace clock, used in the given <i>instance</i>. If <i>instance</i> is NULL, the clock of the main trace instance is returned. The returned string must be freed with free().</p>
<p>The <b>tracefs_list_free()</b> function frees an array of strings, returned by <b>tracefs_event_systems()</b>, <b>tracefs_system_events()</b> and <b>tracefs_tracers()</b> APIs.</p>
<p>The <b>tracefs_list_add()</b> function adds <i>string</i> to the string <i>list</i>. If <i>list</i> is NULL, then a new list is created with the first element a copy of <i>string</i>, and the second element will be a NULL pointer. If <i>list</i> is not NULL, then it is reallocated to include a new element and a NULL terminator, and the new allocated array is returned. The list passed in should be ignored, as it wil be freed if a new one was allocated.</p>
<p>The <b>tracefs_list_size()</b> is a fast way to find out the number of elements in a string array that is to be freed with <b>tracefs_list_free()</b>. Note, this depends on meta data that is created for these lists and will not work on normal string arrays like argv.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_tracers()</b> returns array of strings. The last element in that array is a NULL pointer. The array must be freed with <b>tracefs_list_free()</b> API. In case of an error, NULL is returned.</p>
<p>The <b>tracefs_tracer_available()</b> returns true if the <i>tracer</i> is available, and false otherwise.</p>
<p>The <b>tracefs_get_clock()</b> returns string, that must be freed with free(), or NULL in case of an error.</p>
<p>The <b>tracefs_list_add()</b> returns an allocated string array that must be freed with <b>tracefs_list_free()</b> on success or NULL on error. If NULL is returned, then the passed in <i>list</i> is untouched. Thus, <b>tracefs_list_add()</b> should be treated similarly to <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3).</p>
<p>The <b>tracefs_list_size()</b> returns the number of strings in the <i>list</i>. The passed in list must be one that is to be freed with <b>tracefs_list_free()</b> as the list has meta data that is used to determine the size and this does not work on any normal string array like argv.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
char **tracers = tracefs_tracers(NULL);
        if (tracers) {
                /* Got tracer plugins from the top trace instance */
                ...
                tracefs_list_free(tracers);
        }
....
char *clock = tracefs_get_clock(NULL);
        if (clock) {
                /* Got current trace clock of the top trace instance */
                ...
                free(clock);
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
