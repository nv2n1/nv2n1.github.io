---
title: "tep_set_file_bigendian(3)"
name: "tep_set_file_bigendian"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_set_file_bigendian/"
description: "tep_is_file_bigendian, tep_set_file_bigendian – Get / set the endianness of the raw data being accessed by the tep handler."
---

<p>tep_is_file_bigendian, tep_set_file_bigendian – Get / set the endianness of the raw data being accessed by the tep handler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum tep_endian {
        TEP_LITTLE_ENDIAN = 0,
        TEP_BIG_ENDIAN
};
bool tep_is_file_bigendian(struct tep_handle *tep);
void tep_set_file_bigendian(struct tep_handle *tep, enum tep_endian endian);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_is_file_bigendian()</b> function gets the endianness of the raw data, being accessed by the tep handler. The <i>tep</i> argument is trace event parser context.</p>
<p>The <b>tep_set_file_bigendian()</b> function sets the endianness of raw data being accessed by the tep handler. The <i>tep</i> argument is trace event parser context.</p>
 <pre>The <i>endian</i> argument is the endianness:
        <i>TEP_LITTLE_ENDIAN</i> - the raw data is in little endian format,
        <i>TEP_BIG_ENDIAN</i> - the raw data is in big endian format.</pre> <h2>RETURN VALUE</h2>
<p>The <b>tep_is_file_bigendian()</b> function returns true if the data is in bigendian format, false otherwise.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
        tep_set_file_bigendian(tep, TEP_LITTLE_ENDIAN);
...
        if (tep_is_file_bigendian(tep)) {
                /* The raw data is in big endian */
        } else {
                /* The raw data is in little endian */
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
