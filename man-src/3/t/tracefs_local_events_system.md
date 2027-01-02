---
title: "tracefs_local_events_system(3)"
name: "tracefs_local_events_system"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_local_events_system/"
description: "tracefs_local_events, tracefs_local_events_system, tracefs_fill_local_events, tracefs_load_cmdlines, tracefs_load_headers – Initialize a tep handler with trace events from the local system."
---

<p>tracefs_local_events, tracefs_local_events_system, tracefs_fill_local_events, tracefs_load_cmdlines, tracefs_load_headers – Initialize a tep handler with trace events from the local system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tep_handle *tracefs_local_events(const char *tracing_dir);
struct tep_handle *tracefs_local_events_system(const char *tracing_dir, const char * const *sys_names);
int tracefs_fill_local_events(const char *tracing_dir, struct tep_handle *tep, int *parsing_failures);
int tracefs_load_cmdlines(const char *tracing_dir, struct tep_handle *tep);
int tracefs_load_headers(const char *tracing_dir, struct tep_handle *tep);</code></pre><h2>DESCRIPTION</h2>
<p>Functions for initializing a tep handler with trace events from the local system.</p>
<p>The <b>tracefs_local_events()</b> function allocates a new <i>tep</i> handler and initializes it with events from all trace systems, located in the given <i>tracing_dir</i> directory. This could be NULL or the location of the tracefs mount point for the trace systems of the local machine, or it may be a path to a copy of the tracefs directory from another machine.</p>
<p>The <b>tracefs_local_events_system()</b> function allocates a new <i>tep</i> handler and initializes it with events from specified trace systems <i>sys_names</i>, located in the given <i>tracing_dir</i> directory. This could be NULL or the location of the tracefs mount point for the trace systems of the local machine, or it may be a path to a copy of the tracefs directory from another machine. The <i>sys_names</i> argument is an array of trace system names, that will be used for <i>tep</i> handler initialization. The last element in that array must be a NULL pointer.</p>
<p>The <b>tracefs_fill_local_events()</b> function initializes already allocated <i>tep</i> handler with events from all trace systems, located in the given <i>tracing_dir</i> directory. This could be NULL or the location of the tracefs mount point for the trace systems of the local machine, or it may be a path to a copy of the tracefs directory from another machine. The <i>tep</i> argument must be a pointer to already allocated tep handler, that is going to be initialized. The <i>parsing_failures</i> argument could be NULL or a pointer to an integer, where the number of failures while parsing the event files are returned.</p>
<p>The above functions will also load the mappings between pids and the process command line names. In some cases the <i>tep</i> handle is created with one of the above before tracing begins. As the mappings get updated during the trace, there may be a need to read the mappings again after the trace. The <b>tracefs_load_cmdlines()</b> does just that. The <i>tracing_dir</i> is the directory of the mount point to load from, or NULL to use the mount point of the tracefs file system.</p>
<p>The <b>tracefs_load_headers()</b> will reade the &quot;header_page&quot; of the events directory that will update the <i>tep</i> handle with information on how to parse the tracing ring buffer sub-buffer.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_local_events()</b> and <b>tracefs_local_events_system()</b> functions return pointer to allocated and initialized <i>tep</i> handler, or NULL in case of an error. The returned <i>tep</i> handler must be freed with <b>tep_free</b>(3).</p>
<p>The <b>tracefs_fill_local_events()</b> function returns -1 in case of an error or 0 otherwise.</p>
<p>The <b>tracefs_load_cmdlines()</b> function returns -1 in case of an error, or 0 otherwise.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
struct tep_handle *tep;
...
        tep = tracefs_local_events(NULL);
        if (!tep) {
                /* Failed to initialise tep handler with local events from top instance */
                ...
        }
...
        tep_free(tep);
...
        const char *systems[] = {&quot;ftrace&quot;, &quot;irq&quot;, NULL};
        tep = tracefs_local_events_system(NULL, systems);
        if (!tep) {
                /* Failed to initialise tep handler with local events from
                 * ftrace and irq systems in top instance.
                 */
                ...
        }
...
        tep_free(tep);
...
        int parsing_failures;
        tep = tep_alloc();
        if (!tep) {
                /* Failed to allocate a tep handler */
                ...
        }
        if (tracefs_fill_local_events(NULL, tep, &amp;parsing_failures) &lt; 0) {
                /* Failed to initialise tep handler with local events from top instance */
        }
        tracefs_load_cmdlines(NULL, tep);
...
        tep_free(tep);</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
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
