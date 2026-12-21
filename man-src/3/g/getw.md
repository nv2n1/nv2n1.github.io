---

title: "getw(3)"
name: "getw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getw/"
description: "getw, putw – input and output of words (ints)"
---

<p>getw, putw – input and output of words (ints)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int getw(FILE *stream);
int putw(int w, FILE *stream);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getw(), putw():</p><pre><code>    Since glibc 2.3.3:
        _XOPEN_SOURCE &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200112L)
            || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE
    Before glibc 2.3.3:
        _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>getw</b>() reads a word (that is, an <i>int</i>) from <i>stream</i>. It's provided for compatibility with SVr4. We recommend you use <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3) instead.</p>
<p><b>putw</b>() writes the word <i>w</i> (that is, an <i>int</i>) to <i>stream</i>. It is provided for compatibility with SVr4, but we recommend you use <b><a href="/docs/linux/man/3-fwrite/">fwrite</a></b>(3) instead.</p> <h2>RETURN VALUE</h2>
<p>Normally, <b>getw</b>() returns the word read, and <b>putw</b>() returns 0. On error, they return <b>EOF</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getw (), putw ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4, SUSv2.</p> <h2>BUGS</h2>
<p>The value returned on error is also a legitimate data value. <b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3) can be used to distinguish between the two cases.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3), <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3), <b><a href="/docs/linux/man/3-fwrite/">fwrite</a></b>(3), <b><a href="/docs/linux/man/3-getc/">getc</a></b>(3), <b><a href="/docs/linux/man/3-putc/">putc</a></b>(3)</p>
