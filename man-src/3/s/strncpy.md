---
title: "strncpy(3)"
name: "strncpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strncpy/"
description: "strncpy – nonstring copy"
---

<p>strncpy – nonstring copy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
char *strncpy(size_t dsize;
              char dst[restrict dsize], const char *restrict src,
              size_t dsize);</code></pre><h2>DESCRIPTION</h2>
<p>This function copies non-null characters from the string pointed to by <i>src</i> into the array pointed to by <i>dst</i>. If the source has too few non-null bytes to fill the destination, it pads the destination with trailing null bytes. If the destination buffer, limited by its size, isn't large enough to hold the copy, the resulting character sequence is truncated.</p>
<p>It is equivalent to</p>

<pre>stpncpy(dst, src, dsize), dst
</pre><h2>RETURN VALUE</h2>
<p><i>dst</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strncpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>The name of this function is confusing. This function produces a null-padded character sequence, not a string (see <b>string_copying</b>(7)). For example:</p>

<pre>strncpy(buf, &quot;1&quot;, 5);       // { '1',   0,   0,   0,   0 }
strncpy(buf, &quot;1234&quot;, 5);    // { '1', '2', '3', '4',   0 }
strncpy(buf, &quot;12345&quot;, 5);   // { '1', '2', '3', '4', '5' }
strncpy(buf, &quot;123456&quot;, 5);  // { '1', '2', '3', '4', '5' }
</pre><p>It's impossible to distinguish truncation by the result of the call, from a character sequence that just fits the destination buffer; truncation should be detected by comparing the length of the input string with the size of the destination buffer.</p> <h2>EXAMPLES</h2>
<p>This function is intended to be used only for writing to fixed-width null-padded character arrays, such as those in <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5) members.</p>

<pre>strncpy(utmp-&gt;ut_user, &quot;foo&quot;, countof(utmp-&gt;ut_user));
</pre><h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b>string_copying</b>(7)</p>
