---
title: "tep_parse_header_page(3)"
name: "tep_parse_header_page"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_parse_header_page/"
description: "tep_parse_header_page – Parses the data stored in the header page."
---

<p>tep_parse_header_page – Parses the data stored in the header page.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_parse_header_page(struct tep_handle *tep, char *buf, unsigned long size, int long_size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_parse_header_page()</b> function parses the header page data from <i>buf</i>, and initializes the <i>tep</i>, trace event parser context, with it. The buffer <i>buf</i> is with <i>size</i>, and is supposed to be copied from tracefs/events/header_page.</p>
<p>Some old kernels do not have header page info, in this case the <b>tep_parse_header_page()</b> function can be called with <i>size</i> equal to 0. The <i>tep</i> context is initialized with default values. The <i>long_size</i> can be used in this use case, to set the size of a long integer to be used.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_parse_header_page()</b> function returns 0 in case of success, or -1 in case of an error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
char *buf;
int size;
buf = read_file(&quot;/sys/kernel/tracing/events/header_page&quot;, &amp;size);
if (tep_parse_header_page(tep, buf, size, sizeof(unsigned long)) != 0) {
        /* Failed to parse the header page */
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
