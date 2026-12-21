---

title: "clearerr(3)"
name: "clearerr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clearerr/"
description: "clearerr, feof, ferror – check and reset stream status"
---

<p>clearerr, feof, ferror – check and reset stream status</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
void clearerr(FILE *stream);
int feof(FILE *stream);
int ferror(FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>clearerr</b>() clears the end-of-file and error indicators for the stream pointed to by <i>stream</i>.</p>
<p>The function <b>feof</b>() tests the end-of-file indicator for the stream pointed to by <i>stream</i>, returning nonzero if it is set. The end-of-file indicator can be cleared only by the function <b>clearerr</b>().</p>
<p>The function <b>ferror</b>() tests the error indicator for the stream pointed to by <i>stream</i>, returning nonzero if it is set. The error indicator can be reset only by the <b>clearerr</b>() function.</p>
<p>For nonlocking counterparts, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>feof</b>() function returns nonzero if the end-of-file indicator is set for <i>stream</i>; otherwise, it returns zero.</p>
<p>The <b>ferror</b>() function returns nonzero if the error indicator is set for <i>stream</i>; otherwise, it returns zero.</p> <h2>ERRORS</h2>
<p>These functions should not fail and do not set <i>errno</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>clearerr (), feof (), ferror ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>POSIX.1-2008 specifies that these functions shall not change the value of <i>errno</i> if <i>stream</i> is valid.</p> <h2>CAVEATS</h2>
<p>Normally, programs should read the return value of an input function, such as <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3), before using functions of the <b><a href="/docs/linux/man/3-feof/">feof</a></b>(3) family. Only when the function returned the sentinel value <b>EOF</b> it makes sense to distinguish between the end of a file or an error with <b><a href="/docs/linux/man/3-feof/">feof</a></b>(3) or <b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-fdopen/">fdopen</a></b>(3), <b><a href="/docs/linux/man/3-fileno/">fileno</a></b>(3), <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
