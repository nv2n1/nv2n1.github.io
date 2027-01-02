---
title: "tep_strerror(3)"
name: "tep_strerror"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_strerror/"
description: "tep_strerror – Returns a string describing regular errno and tep error number."
---

<p>tep_strerror – Returns a string describing regular errno and tep error number.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_strerror(struct tep_handle *tep, enum tep_errno errnum, char *buf, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_strerror()</b> function converts tep error number into a human readable string. The <i>tep</i> argument is trace event parser context. The <i>errnum</i> is a regular errno, defined in errno.h, or a tep error number. The string, describing this error number is copied in the <i>buf</i> argument. The <i>buflen</i> argument is the size of the <i>buf</i>.</p>
<p>It as a thread safe wrapper around strerror_r(). The library function has two different behaviors - POSIX and GNU specific. The <b>tep_strerror()</b> API always behaves as the POSIX version - the error string is copied in the user supplied buffer.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_strerror()</b> function returns 0, if a valid <i>errnum</i> is passed and the string is copied into <i>buf</i>. If <i>errnum</i> is not a valid error number, -1 is returned and <i>buf</i> is not modified.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
char buf[32];
char *pool = calloc(1, 128);
if (tep == NULL) {
        tep_strerror(tep, TEP_ERRNO__MEM_ALLOC_FAILED, buf, 32);
        printf (&quot;The pool is not initialized, %s&quot;, buf);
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
