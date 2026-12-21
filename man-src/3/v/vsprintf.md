---
title: "vsprintf(3)"
name: "vsprintf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vsprintf/"
description: "sprintf, vsprintf – string print formatted"
---

<p>sprintf, vsprintf – string print formatted</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int sprintf(char *restrict str,
            const char *restrict format, ...);
int vsprintf(char *restrict str,
            const char *restrict format, va_list ap);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>snprintf(), vsnprintf():</p><pre><code>    _XOPEN_SOURCE &gt;= 500 || _ISOC99_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are equivalent to <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3) and <b><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></b>(3), except that no check for buffer overrun is performed (see BUGS below).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sprintf (), vsprintf ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001.</p> <h2>BUGS</h2>
<p>See <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3).</p> <h3>sprintf(), vsprintf()</h3>
<p>Because <b>sprintf</b>() and <b>vsprintf</b>() assume an arbitrarily long string, callers must be careful not to overflow the actual space; this is often impossible to assure. Note that the length of the strings produced is locale-dependent and difficult to predict. Use <b>snprintf</b>() and <b>vsnprintf</b>() instead (or <b><a href="/docs/linux/man/3-asprintf/">asprintf</a></b>(3) and <b><a href="/docs/linux/man/3-vasprintf/">vasprintf</a></b>(3)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-asprintf/">asprintf</a></b>(3), <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3)</p>
