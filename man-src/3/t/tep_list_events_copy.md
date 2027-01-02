---
title: "tep_list_events_copy(3)"
name: "tep_list_events_copy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_list_events_copy/"
description: "tep_list_events, tep_list_events_copy – Get list of events, sorted by given criteria."
---

<p>tep_list_events, tep_list_events_copy – Get list of events, sorted by given criteria.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum tep_event_sort_type {
        TEP_EVENT_SORT_ID,
        TEP_EVENT_SORT_NAME,
        TEP_EVENT_SORT_SYSTEM,
};
struct tep_event **tep_list_events(struct tep_handle *tep, enum tep_event_sort_type sort_type);
struct tep_event **tep_list_events_copy(struct tep_handle *tep, enum tep_event_sort_type sort_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_list_events()</b> function returns an array of pointers to the events, sorted by the <i>sort_type</i> criteria. The last element of the array is NULL. The returned memory must not be freed, it is managed by the library. The function is not thread safe. The <i>tep</i> argument is trace event parser context. The <i>sort_type</i> argument is the required sort criteria:</p>
 <pre>        <i>TEP_EVENT_SORT_ID</i>     - sort by the event ID.
        <i>TEP_EVENT_SORT_NAME</i>   - sort by the event (name, system, id) triplet.
        <i>TEP_EVENT_SORT_SYSTEM</i> - sort by the event (system, name, id) triplet.</pre> <p>The <b>tep_list_events_copy()</b> is a thread safe version of <i>tep_list_events()</i>. It has the same behavior, but the returned array is allocated internally and must be freed by the caller. Note that the content of the array must not be freed (see the EXAMPLE below).</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_list_events()</b> function returns an array of pointers to events. In case of an error, NULL is returned. The returned array must not be freed, it is managed by the library.</p>
<p>The <b>tep_list_events_copy()</b> function returns an array of pointers to events. In case of an error, NULL is returned. The returned array must be freed by the caller.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
int i;
struct tep_event_format **events;
i=0;
events = tep_list_events(tep, TEP_EVENT_SORT_ID);
if (events == NULL) {
        /* Failed to get the events, sorted by ID */
} else {
        while(events[i]) {
                /* walk through the list of the events, sorted by ID */
                i++;
        }
}
i=0;
events = tep_list_events_copy(tep, TEP_EVENT_SORT_NAME);
if (events == NULL) {
        /* Failed to get the events, sorted by name */
} else {
        while(events[i]) {
                /* walk through the list of the events, sorted by name */
                i++;
        }
        free(events);
}
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, author of this man page.</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtraceevent is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git/</b></p> <h2>NOTES</h2>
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
