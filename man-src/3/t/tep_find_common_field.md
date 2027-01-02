---
title: "tep_find_common_field(3)"
name: "tep_find_common_field"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_find_common_field/"
description: "tep_find_common_field, tep_find_field, tep_find_any_field – Search for a field in an event."
---

<p>tep_find_common_field, tep_find_field, tep_find_any_field – Search for a field in an event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
struct tep_format_field *tep_find_common_field(struct tep_event *event, const char *name);
struct tep_format_field *tep_find_field(struct tep_event_ormat *event, const char *name);
struct tep_format_field *tep_find_any_field(struct tep_event *event, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>These functions search for a field with given name in an event. The field returned can be used to find the field content from within a data record.</p>
<p>The <b>tep_find_common_field()</b> function searches for a common field with <i>name</i> in the <i>event</i>.</p>
<p>The <b>tep_find_field()</b> function searches for an event specific field with <i>name</i> in the <i>event</i>.</p>
<p>The <b>tep_find_any_field()</b> function searches for any field with <i>name</i> in the <i>event</i>.</p> <h2>RETURN VALUE</h2>
<p>The <i>tep_find_common_field(), </i><i></i><b>tep_find_field()</b><i> and _tep_find_any_field()</i> functions return a pointer to the found field, or NULL in case there is no field with the requested name.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
void get_htimer_info(struct tep_handle *tep, struct tep_record *record)
{
        struct tep_format_field *field;
        struct tep_event *event;
        long long softexpires;
        int mode;
        int pid;
        event = tep_find_event_by_name(tep, &quot;timer&quot;, &quot;hrtimer_start&quot;);
        field = tep_find_common_field(event, &quot;common_pid&quot;);
        if (field == NULL) {
                /* Cannot find &quot;common_pid&quot; field in the event */
        } else {
                /* Get pid from the data record */
                pid = tep_read_number(tep, record-&gt;data + field-&gt;offset,
                                      field-&gt;size);
        }
        field = tep_find_field(event, &quot;softexpires&quot;);
        if (field == NULL) {
                /* Cannot find &quot;softexpires&quot; event specific field in the event */
        } else {
                /* Get softexpires parameter from the data record */
                softexpires = tep_read_number(tep, record-&gt;data + field-&gt;offset,
                                              field-&gt;size);
        }
        field = tep_find_any_field(event, &quot;mode&quot;);
        if (field == NULL) {
                /* Cannot find &quot;mode&quot; field in the event */
        } else
        {
                /* Get mode parameter from the data record */
                mode = tep_read_number(tep, record-&gt;data + field-&gt;offset,
                                       field-&gt;size);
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
