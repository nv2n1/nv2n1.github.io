---
title: "tep_find_event_by_record(3)"
name: "tep_find_event_by_record"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_find_event_by_record/"
description: "tep_find_event, tep_find_event_by_name, tep_find_event_by_record, tep_record_is_event – Find events by given key."
---

<p>tep_find_event, tep_find_event_by_name, tep_find_event_by_record, tep_record_is_event – Find events by given key.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
struct tep_event *tep_find_event(struct tep_handle *tep, int id);
struct tep_event *tep_find_event_by_name(struct tep_handle *tep, const char *sys, const char *name);
struct tep_event *tep_find_event_by_record(struct tep_handle *tep, struct tep_record *record);
bool tep_record_is_event(struct tep_record *record, struct tep_event *event);</code></pre><h2>DESCRIPTION</h2>
<p>This set of functions can be used to search for an event, based on a given criteria. All functions require a pointer to a <i>tep</i>, trace event parser context.</p>
<p>The <b>tep_find_event()</b> function searches for an event by given event <i>id</i>. The event ID is assigned dynamically and can be viewed in event’s format file, &quot;ID&quot; field.</p>
<p>The <b>tep_find_event_by_name()</b> function searches for an event by given event <i>name</i>, under the system <i>sys</i>. If the <i>sys</i> is NULL (not specified), the first event with <i>name</i> is returned.</p>
<p>The <b>tep_find_event_by_record()</b> function searches for an event from a given <i>record</i>.</p>
<p>The <b>tep_record_is_event()</b> function tests if the given <i>record</i> is of the type of the <i>event</i>. This is normally used to know if the <i>record</i> being processed is of an <i>event</i> where further processing should be done.</p> <h2>RETURN VALUE</h2>
<p>All these functions except <b>tep_record_is_event()</b> return a pointer to the found event, or NULL if there is no such event.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
struct tep_event *event;
event = tep_find_event(tep, 1857);
if (event == NULL) {
        /* There is no event with ID 1857 */
}
event = tep_find_event_by_name(tep, &quot;kvm&quot;, &quot;kvm_exit&quot;);
if (event == NULL) {
        /* There is no kvm_exit event, from kvm system */
}
void event_from_record(struct tep_record *record)
{
 struct tep_event *event = tep_find_event_by_record(tep, record);
        if (event == NULL) {
                /* There is no event from given record */
        }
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
