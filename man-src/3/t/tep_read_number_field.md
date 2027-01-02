---
title: "tep_read_number_field(3)"
name: "tep_read_number_field"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_read_number_field/"
description: "tep_read_number_field – Reads a number from raw data."
---

<p>tep_read_number_field – Reads a number from raw data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_read_number_field(struct tep_format_field *field, const void *data, unsigned long long *value);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_read_number_field()</b> function reads the value of the <i>field</i> from the raw <i>data</i> and stores it in the <i>value</i>. The function sets the <i>value</i> according to the endianness of the raw data and the current machine and stores it in <i>value</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_read_number_field()</b> function retunrs 0 in case of success, or -1 in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
struct tep_event *event = tep_find_event_by_name(tep, &quot;timer&quot;, &quot;hrtimer_start&quot;);
...
void process_record(struct tep_record *record)
{
        unsigned long long pid;
        struct tep_format_field *field_pid = tep_find_common_field(event, &quot;common_pid&quot;);
        if (tep_read_number_field(field_pid, record-&gt;data, &amp;pid) != 0) {
                /* Failed to get &quot;common_pid&quot; value */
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
