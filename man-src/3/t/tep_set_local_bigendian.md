---
title: "tep_set_local_bigendian(3)"
name: "tep_set_local_bigendian"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_set_local_bigendian/"
description: "tep_is_bigendian, tep_is_local_bigendian, tep_set_local_bigendian – Get / set the endianness of the local machine."
---

<p>tep_is_bigendian, tep_is_local_bigendian, tep_set_local_bigendian – Get / set the endianness of the local machine.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum tep_endian {
        TEP_LITTLE_ENDIAN = 0,
        TEP_BIG_ENDIAN
};
int tep_is_bigendian(void);
bool tep_is_local_bigendian(struct tep_handle *tep);
void tep_set_local_bigendian(struct tep_handle *tep, enum tep_endian endian);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_is_bigendian()</b> gets the endianness of the machine, executing the function.</p>
<p>The <b>tep_is_local_bigendian()</b> function gets the endianness of the local machine, saved in the <i>tep</i> handler. The <i>tep</i> argument is the trace event parser context. This API is a bit faster than <b>tep_is_bigendian()</b>, as it returns cached endianness of the local machine instead of checking it each time.</p>
<p>The <b>tep_set_local_bigendian()</b> function sets the endianness of the local machine in the <i>tep</i> handler. The <i>tep</i> argument is trace event parser context. The <i>endian</i> argument is the endianness:</p>
 <pre>        <i>TEP_LITTLE_ENDIAN</i> - the machine is little endian,
        <i>TEP_BIG_ENDIAN</i> - the machine is big endian.</pre> <h2>RETURN VALUE</h2>
<p>The <b>tep_is_bigendian()</b> function returns non zero if the endianness of the machine, executing the code, is big endian and zero otherwise.</p>
<p>The <b>tep_is_local_bigendian()</b> function returns true, if the endianness of the local machine, saved in the <i>tep</i> handler, is big endian, or false otherwise.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
        if (tep_is_bigendian())
                tep_set_local_bigendian(tep, TEP_BIG_ENDIAN);
        else
                tep_set_local_bigendian(tep, TEP_LITTLE_ENDIAN);
...
        if (tep_is_local_bigendian(tep))
                printf(&quot;This machine you are running on is bigendian\n&quot;);
        else
                printf(&quot;This machine you are running on is little endian\n&quot;);</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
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
