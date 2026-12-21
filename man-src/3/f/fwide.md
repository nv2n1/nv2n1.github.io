---

title: "fwide(3)"
name: "fwide"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fwide/"
description: "fwide – set and determine the orientation of a FILE stream"
---

<p>fwide – set and determine the orientation of a FILE stream</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
int fwide(FILE *stream, int mode);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fwide():</p><pre><code>    _XOPEN_SOURCE &gt;= 500 || _ISOC99_SOURCE
        || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>When <i>mode</i> is zero, the <b>fwide</b>() function determines the current orientation of <i>stream</i>. It returns a positive value if <i>stream</i> is wide-character oriented, that is, if wide-character I/O is permitted but char I/O is disallowed. It returns a negative value if <i>stream</i> is byte oriented—that is, if char I/O is permitted but wide-character I/O is disallowed. It returns zero if <i>stream</i> has no orientation yet; in this case the next I/O operation might change the orientation (to byte oriented if it is a char I/O operation, or to wide-character oriented if it is a wide-character I/O operation).</p>
<p>Once a stream has an orientation, it cannot be changed and persists until the stream is closed.</p>
<p>When <i>mode</i> is nonzero, the <b>fwide</b>() function first attempts to set <i>stream</i>'s orientation (to wide-character oriented if <i>mode</i> is greater than 0, or to byte oriented if <i>mode</i> is less than 0). It then returns a value denoting the current orientation, as above.</p> <h2>RETURN VALUE</h2>
<p>The <b>fwide</b>() function returns the stream's orientation, after possibly changing it. A positive return value means wide-character oriented. A negative return value means byte oriented. A return value of zero means undecided.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>Wide-character output to a byte oriented stream can be performed through the <b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3) function with the <b>%lc</b> and <b>%ls</b> directives.</p>
<p>Char oriented output to a wide-character oriented stream can be performed through the <b><a href="/docs/linux/man/3-fwprintf/">fwprintf</a></b>(3) function with the <b>%c</b> and <b>%s</b> directives.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3), <b><a href="/docs/linux/man/3-fwprintf/">fwprintf</a></b>(3)</p>
