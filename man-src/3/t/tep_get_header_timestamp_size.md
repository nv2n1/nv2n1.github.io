---
title: "tep_get_header_timestamp_size(3)"
name: "tep_get_header_timestamp_size"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_get_header_timestamp_size/"
description: "tep_get_header_page_size, tep_get_header_timestamp_size, tep_is_old_format – Get the data stored in the header page, in kernel context."
---

<p>tep_get_header_page_size, tep_get_header_timestamp_size, tep_is_old_format – Get the data stored in the header page, in kernel context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_get_header_page_size(struct tep_handle *tep);
int tep_get_header_timestamp_size(struct tep_handle *tep);
bool tep_is_old_format(struct tep_handle *tep);</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information from kernel context, stored in tracefs events/header_page. Old kernels do not have header page info, so default values from user space context are used.</p>
<p>The <b>tep_get_header_page_size()</b> function returns the size of a long integer, in kernel context. The <i>tep</i> argument is trace event parser context. This information is retrieved from tracefs events/header_page, &quot;commit&quot; field.</p>
<p>The <b>tep_get_header_timestamp_size()</b> function returns the size of timestamps, in kernel context. The <i>tep</i> argument is trace event parser context. This information is retrieved from tracefs events/header_page, &quot;timestamp&quot; field.</p>
<p>The <b>tep_is_old_format()</b> function returns true if the kernel predates the addition of events/header_page, otherwise it returns false.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_get_header_page_size()</b> function returns the size of a long integer, in bytes.</p>
<p>The <b>tep_get_header_timestamp_size()</b> function returns the size of timestamps, in bytes.</p>
<p>The <b>tep_is_old_format()</b> function returns true, if an old kernel is used to generate the tracing data, which has no event/header_page. If the kernel is new, or <i>tep</i> is NULL, false is returned.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
        int longsize;
        int timesize;
        bool old;
        longsize = tep_get_header_page_size(tep);
        timesize = tep_get_header_timestamp_size(tep);
        old = tep_is_old_format(tep);
        printf (&quot;%s kernel is used to generate the tracing data.\n&quot;,
                old?&quot;Old&quot;:&quot;New&quot;);
        printf(&quot;The size of a long integer is %d bytes.\n&quot;, longsize);
        printf(&quot;The timestamps size is %d bytes.\n&quot;, timesize);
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
