---

title: "atoll(3)"
name: "atoll"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atoll/"
description: "atoi, atol, atoll – convert a string to an integer"
---

<p>atoi, atol, atoll – convert a string to an integer</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int atoi(const char *nptr);
long atol(const char *nptr);
long long atoll(const char *nptr);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>atoll():</p><pre><code>    _ISOC99_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>atoi</b>() function converts the initial portion of the string pointed to by <i>nptr</i> to <i>int</i>. The behavior is the same as</p>

<pre>strtol(nptr, NULL, 10);
</pre><p>except that <b>atoi</b>() does not detect errors.</p>
<p>The <b>atol</b>() and <b>atoll</b>() functions behave the same as <b>atoi</b>(), except that they convert the initial portion of the string to their return type of <i>long</i> or <i>long long</i>.</p> <h2>RETURN VALUE</h2>
<p>The converted value or 0 on error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>atoi (), atol (), atoll ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>POSIX.1 leaves the return value of <b>atoi</b>() on error unspecified. On glibc, musl libc, and uClibc, 0 is returned on error.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001, SVr4, 4.3BSD.</p>
<p>C89 and POSIX.1-1996 include the functions <b>atoi</b>() and <b>atol</b>() only.</p> <h2>BUGS</h2>
<p><i>errno</i> is not set on error so there is no way to distinguish between 0 as an error and as the converted value. No checks for overflow or underflow are done. Only base-10 input can be converted. It is recommended to instead use the <b>strtol</b>() and <b>strtoul</b>() family of functions in new programs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-atof/">atof</a></b>(3), <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3), <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3), <b><a href="/docs/linux/man/3-strtoul/">strtoul</a></b>(3)</p>
