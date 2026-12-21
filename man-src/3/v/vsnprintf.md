---
title: "vsnprintf(3)"
name: "vsnprintf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vsnprintf/"
description: "snprintf, vsnprintf – string print formatted"
---

<p>snprintf, vsnprintf – string print formatted</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int snprintf(size_t size;
            char str[restrict size], size_t size,
            const char *restrict format, ...);
int vsnprintf(size_t size;
            char str[restrict size], size_t size,
            const char *restrict format, va_list ap);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>snprintf(), vsnprintf():</p><pre><code>    _XOPEN_SOURCE &gt;= 500 || _ISOC99_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are similar to <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), except that they write to the character string <i>str</i> instead of a stream.</p>
<p>The functions <b>snprintf</b>() and <b>vsnprintf</b>() write at most <i>size</i> bytes (including the terminating null byte ('\0')) to <i>str</i>.</p>
<p><b>vsnprintf</b>() is equivalent to <b>snprintf</b>(), except that it is called with a <i>va_list</i> instead of a variable number of arguments. This function does not call the <i>va_end</i> macro. Because it invokes the <i>va_arg</i> macro, the value of <i>ap</i> is undefined after the call. See <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3).</p>
<p>C99 and POSIX.1-2001 specify that the results are undefined if a call to <b>snprintf</b>() or <b>vsnprintf</b>() would cause copying to take place between objects that overlap (e.g., if the target string array and one of the supplied input arguments refer to the same buffer). See CAVEATS.</p> <h3>Format of the format string</h3>
<p>See <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>Upon successful return, these functions return the number of bytes printed (excluding the null byte used to end output to strings).</p>
<p>The functions <b>snprintf</b>() and <b>vsnprintf</b>() do not write more than <i>size</i> bytes (including the terminating null byte ('\0')). If the output was truncated due to this limit, then the return value is the number of characters (excluding the terminating null byte) which would have been written to the final string if enough space had been available. Thus, a return value of <i>size</i> or more means that the output was truncated. (See also below under CAVEATS.)</p>
<p>On error, a negative value is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>snprintf (), vsnprintf ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>SUSv2, C99, POSIX.1-2001.</p>
<dl> 
 
<dd>Concerning the return value, SUSv2 and C99 contradict each other: when <b>snprintf</b>() is called with <i>size</i>=0 then SUSv2 stipulates an unspecified return value less than 1, while C99 allows <i>str</i> to be NULL in this case, and gives the return value (as always) as the number of characters that would have been written in case the output string has been large enough. POSIX.1-2001 and later align their specification of <b>snprintf</b>() with C99.</dd>
</dl> <h2>CAVEATS</h2>
<p>Some programs imprudently rely on code such as the following</p>

<pre>snprintf(buf, countof(buf), &quot;%s some further text&quot;, buf);
</pre><p>to append text to <i>buf</i>. However, the standards explicitly note that the results are undefined if source and destination buffers overlap when calling <b>snprintf</b>() and <b>vsnprintf</b>(). Depending on the version of <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) used, and the compiler options employed, calls such as the above will <b>not</b> produce the expected results.</p>
<p>The glibc implementation of the functions <b>snprintf</b>() and <b>vsnprintf</b>() conforms to the C99 standard, that is, behaves as described above, since glibc 2.1. Until glibc 2.0.6, they would return -1 when the output was truncated.</p> <h2>BUGS</h2>
<p>See <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>To allocate a sufficiently large string and print into it (code correct for both glibc 2.0 and glibc 2.1):</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdarg.h&gt;
char *
make_message(const char *fmt, ...)
{
    int n = 0;
    size_t size = 0;
    char *p = NULL;
    va_list ap;
    /* Determine required size.  */
    va_start(ap, fmt);
    n = vsnprintf(p, size, fmt, ap);
    va_end(ap);
    if (n &lt; 0)
        return NULL;
    size = (size_t) n + 1;      /* One extra byte for '\0' */
    p = malloc(size);
    if (p == NULL)
        return NULL;
    va_start(ap, fmt);
    n = vsnprintf(p, size, fmt, ap);
    va_end(ap);
    if (n &lt; 0) {
        free(p);
        return NULL;
    }
    return p;
}
</pre>
<p>If truncation occurs in glibc versions prior to glibc 2.0.6, this is treated as an error instead of being handled gracefully.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-printf/">printf</a></b>(1), <b><a href="/docs/linux/man/3-asprintf/">asprintf</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-puts/">puts</a></b>(3), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-strfromd/">strfromd</a></b>(3), <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3), <b><a href="/docs/linux/man/3-wprintf/">wprintf</a></b>(3), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5)</p>
