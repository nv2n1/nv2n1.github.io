---
title: "tracefs_event_is_enabled(3)"
name: "tracefs_event_is_enabled"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_event_is_enabled/"
description: "tracefs_event_systems, tracefs_system_events, tracefs_event_enable, tracefs_event_disable, tracefs_event_is_enabled – Work with trace systems and events."
---

<p>tracefs_event_systems, tracefs_system_events, tracefs_event_enable, tracefs_event_disable, tracefs_event_is_enabled – Work with trace systems and events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
enum tracefs_event_state {
        TRACEFS_ERROR = -1,
        TRACEFS_ALL_DISABLED = 0,
        TRACEFS_ALL_ENABLED = 1,
        TRACEFS_SOME_ENABLED = 2,
};
char **tracefs_event_systems(const char *tracing_dir);
char **tracefs_system_events(const char *tracing_dir, const char *system);
int tracefs_event_enable(struct tracefs_instance *instance, const char *system,
                           const char *event);
int tracefs_event_disable(struct tracefs_instance *instance, const char *system,
                            const char *event);
enum tracefs_enable_state tracefs_event_is_enabled(struct tracefs_instance *instance,
                         const char *system, const char *event);</code></pre><h2>DESCRIPTION</h2>
<p>Trace systems and events related APIs.</p>
<p>The <b>tracefs_event_systems()</b> function returns array of strings with the names of all registered trace systems, located in the given <i>tracing_dir</i> directory. This could be NULL or the location of the tracefs mount point for the trace systems of the local machine, or it may be a path to a copy of the tracefs directory from another machine. The last entry in the array is a NULL pointer. The array must be freed with <b>tracefs_list_free()</b> API.</p>
<p>The <b>tracefs_system_events()</b> function returns array of strings with the names of all registered trace events for given trace system specified by <i>system</i>, located in the given <i>tracing_dir</i> directory. This could be NULL or the location of the tracefs mount point for the trace systems of the local machine, or it may be a path to a copy of the tracefs directory from another machine. The last entry in the array as a NULL pointer. The array must be freed with <b>tracefs_list_free()</b> API.</p>
<p>The <b>tracefs_event_enable()</b> function enables a given event based on the <i>system</i> and <i>event</i> passed in for the given <i>instance</i>. If <i>instance</i> is NULL, then the top level tracing directory is used. If <i>system</i> and <i>event</i> are both NULL, then all events are enabled for the <i>instance</i>. If <i>event</i> is NULL then all events within the <i>system</i> are enabled. If <i>system</i> is NULL, then all systems are searched and any event within a system that matches <i>event</i> is enabled. Both <i>system</i> and <i>event</i> may be regular expressions as defined by <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3).</p>
<p>The <b>tracefs_event_disable()</b> function disables the events that match the <i>system</i> and <i>event</i> parameters for the given <i>instance</i>. What events are disable follow the same rules as <b>tracefs_event_enable()</b> for matching events. That is, if <i>instance</i> is NULL, then the top level tracing directory is used. If both <i>system</i> and <i>event</i> are NULL then all events are disabled for the given <i>instance</i>, and so on.</p>
<p>The <b>tracefs_event_is_enabled()</b> returns if an event is enabled, a set of events are enabled, a system is enabled, or all events are enabled. If both <i>system</i> and <i>event</i> are NULL, then it returns the enable state of all events. If <i>system</i> is not NULL and <i>event</i> is NULL, then it will check if all the events in all the systems that <i>system</i> and return the enable state of those events. If <i>system</i> is NULL and <i>event</i> is not NULL, then it will match all the events in all systems that match <i>event</i> and return their enabled state. If both <i>system</i> and <i>event</i> are not NULL, then it will return the enabled state of all matching events. The enabled state is defined as:</p>
<p><b>TRACEFS_ERROR</b> - An error occurred including no event were matched.</p>
<p><b>TRACEFS_ALL_DISABLED</b> - All matching events are disabled.</p>
<p><b>TRACEFS_ALL_ENABLED</b> - All matching events are enabled.</p>
<p><b>TRACEFS_SOME_ENABLED</b> - Some matching events were enabled while others were not.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_event_systems()</b> and <b>tracefs_system_events()</b> functions return an array of strings. The last element in that array is a NULL pointer. The array must be freed with <b>tracefs_list_free()</b> API. In case of an error, NULL is returned.</p>
<p>Both <b>tracefs_event_enable()</b> and <b>tracefs_event_disable()</b> return 0 if they found any matching events (Note it does not check the previous status of the event. If <b>tracefs_event_enable()</b> finds an event that is already enabled, and there are no other errors, then it will return 0). If an error occurs, even if other events were found, it will return -1 and errno will be set. If no errors occur, but no events are found that match the <i>system</i> and <i>event</i> parameters, then -1 is returned and errno is not set.</p>
<p>The <b>tracefs_event_is_enabled()</b> returns the enabled status of the matching events or TRACEFS_ERROR on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
char **systems = tracefs_event_systems(NULL);
        if (systems) {
                int i = 0;
                /* Got registered trace systems from the top trace instance */
                while (systems[i]) {
                        char **events = tracefs_system_events(NULL, systems[i]);
                        if (events) {
                                /* Got registered events in system[i] from the top trace instance */
                                int j = 0;
                                while (events[j]) {
                                        /* Got event[j] in system[i] from the top trace instance */
                                        j++;
                                }
                                tracefs_list_free(events);
                        }
                        i++;
                }
                tracefs_list_free(systems);
        }
....
static int records_walk(struct tep_event *tep, struct tep_record *record, int cpu, void *context)
{
        /* Got recorded event on cpu */
        return 0;
}
...
struct tep_handle *tep = tracefs_local_events(NULL);
        if (!tep) {
                /* Failed to initialise tep handler with local events */
                ...
        }
        errno = 0;
        ret = tracefs_event_enable(NULL, &quot;sched&quot;, NULL);
        if (ret &lt; 0 &amp;&amp; !errno)
                printf(&quot;Could not find 'sched' events\n&quot;);
        tracefs_event_enable(NULL, &quot;irq&quot;, &quot;irq_handler_\(enter\|exit\)&quot;);
        if (tracefs_iterate_raw_events(tep, NULL, NULL, 0, records_walk, NULL) &lt; 0) {
                /* Error walking through the recorded raw events */
        }
        /* Disable all events */
        tracefs_event_disable(NULL, NULL, NULL);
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
