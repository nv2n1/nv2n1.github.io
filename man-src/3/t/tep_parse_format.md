---
title: "tep_parse_format(3)"
name: "tep_parse_format"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_parse_format/"
description: "tep_parse_event, tep_parse_format – Parse the event format information"
---

<p>tep_parse_event, tep_parse_format – Parse the event format information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum tep_errno tep_parse_event(struct tep_handle *tep, const char *buf, unsigned long size, const char *sys);
enum tep_errno tep_parse_format(struct tep_handle *tep, struct tep_event **eventp, const char *buf, unsigned long size, const char *sys);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_parse_event()</b> function parses the event format and creates an event structure to quickly parse raw data for a given event. The <i>tep</i> argument is the trace event parser context. The created event structure is stored in the <i>tep</i> context. The <i>buf</i> argument is a buffer with <i>size</i>, where the event format data is. The event format data can be taken from tracefs/events/.../.../format files. The <i>sys</i> argument is the system of the event.</p>
<p>The <b>tep_parse_format()</b> function does the same as <b>tep_parse_event()</b>. The only difference is in the extra <i>eventp</i> argument, where the newly created event structure is returned.</p> <h2>RETURN VALUE</h2>
<p>Both <b>tep_parse_event()</b> and <b>tep_parse_format()</b> functions return 0 on success, or TEP_ERRNO__... in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
char *buf;
int size;
struct tep_event *event = NULL;
buf = read_file(&quot;/sys/kernel/tracing/events/ftrace/print/format&quot;, &amp;size);
if (tep_parse_event(tep, buf, size, &quot;ftrace&quot;) != 0) {
        /* Failed to parse the ftrace print format */
}
if (tep_parse_format(tep, &amp;event, buf, size, &quot;ftrace&quot;) != 0) {
        /* Failed to parse the ftrace print format */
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
