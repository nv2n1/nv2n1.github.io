---
title: "tep_get_events_count(3)"
name: "tep_get_events_count"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_get_events_count/"
description: "tep_get_event, tep_get_first_event, tep_get_events_count – Access events."
---

<p>tep_get_event, tep_get_first_event, tep_get_events_count – Access events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
struct tep_event *tep_get_event(struct tep_handle *tep, int index);
struct tep_event *tep_get_first_event(struct tep_handle *tep);
int tep_get_events_count(struct tep_handle *tep);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_get_event()</b> function returns a pointer to event at the given <i>index</i>. The <i>tep</i> argument is trace event parser context, the <i>index</i> is the index of the requested event.</p>
<p>The <b>tep_get_first_event()</b> function returns a pointer to the first event. As events are stored in an array, this function returns the pointer to the beginning of the array. The <i>tep</i> argument is trace event parser context.</p>
<p>The <b>tep_get_events_count()</b> function returns the number of the events in the array. The <i>tep</i> argument is trace event parser context.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_get_event()</b> returns a pointer to the event located at <i>index</i>. NULL is returned in case of error, in case there are no events or <i>index</i> is out of range.</p>
<p>The <b>tep_get_first_event()</b> returns a pointer to the first event. NULL is returned in case of error, or in case there are no events.</p>
<p>The <b>tep_get_events_count()</b> returns the number of the events. 0 is returned in case of error, or in case there are no events.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
int i,count = tep_get_events_count(tep);
struct tep_event *event, *events = tep_get_first_event(tep);
if (events == NULL) {
        /* There are no events */
} else {
        for (i = 0; i &lt; count; i++) {
                event = (events+i);
                /* process events[i] */
        }
        /* Get the last event */
        event = tep_get_event(tep, count-1);
}</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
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
