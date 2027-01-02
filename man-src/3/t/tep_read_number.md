---
title: "tep_read_number(3)"
name: "tep_read_number"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_read_number/"
description: "tep_read_number – Reads a number from raw data."
---

<p>tep_read_number – Reads a number from raw data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
unsigned long long tep_read_number(struct tep_handle *tep, const void *ptr, int size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_read_number()</b> function reads an integer from raw data, taking into account the endianness of the raw data and the current host. The <i>tep</i> argument is the trace event parser context. The <i>ptr</i> is a pointer to the raw data, where the integer is, and the <i>size</i> is the size of the integer.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_read_number()</b> function returns the integer in the byte order of the current host. In case of an error, 0 is returned.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
void process_record(struct tep_record *record)
{
        int offset = 24;
        int data = tep_read_number(tep, record-&gt;data + offset, 4);
        /* Read the 4 bytes at the offset 24 of data as an integer */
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
