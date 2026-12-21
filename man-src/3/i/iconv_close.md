---

title: "iconv_close(3)"
name: "iconv_close"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iconv_close/"
description: "iconv_close – deallocate descriptor for character set conversion"
---

<p>iconv_close – deallocate descriptor for character set conversion</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iconv.h&gt;
int iconv_close(iconv_t cd);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iconv_close</b>() function deallocates a conversion descriptor <i>cd</i> previously allocated using <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>iconv_close</b>() returns 0; otherwise, it returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>iconv_close ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3)</p>
