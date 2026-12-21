---

title: "fseeko(3)"
name: "fseeko"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fseeko/"
description: "fseeko, ftello – seek to or report file position"
---

<p>fseeko, ftello – seek to or report file position</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int fseeko(FILE *stream, off_t offset, int whence);
off_t ftello(FILE *stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>fseeko(), ftello():</p><pre><code>    _FILE_OFFSET_BITS == 64 || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fseeko</b>() and <b>ftello</b>() functions are identical to <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3) and <b><a href="/docs/linux/man/3-ftell/">ftell</a></b>(3) (see <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3)), respectively, except that the <i>offset</i> argument of <b>fseeko</b>() and the return value of <b>ftello</b>() is of type <i>off_t</i> instead of <i>long</i>.</p>
<p>On some architectures, both <i>off_t</i> and <i>long</i> are 32-bit types, but defining <b>_FILE_OFFSET_BITS</b> with the value 64 (before including <i>any</i> header files) will turn <i>off_t</i> into a 64-bit type.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, <b>fseeko</b>() returns 0, while <b>ftello</b>() returns the current offset. Otherwise, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See the ERRORS in <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fseeko (), ftello ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001, SUSv2.</p> <h2>NOTES</h2>
<p>The declarations of these functions can also be obtained by defining the obsolete <b>_LARGEFILE_SOURCE</b> feature test macro.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3)</p>
