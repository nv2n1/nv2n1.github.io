---
title: "strfromd(3)"
name: "strfromd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strfromd/"
description: "strfromd, strfromf, strfroml – string from float"
---

<p>strfromd, strfromf, strfroml – string from float</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int strfromd(size_t n;
             char str[restrict n], size_t n,
             const char *restrict format, double fp);
int strfromf(size_t n;
             char str[restrict n], size_t n,
             const char *restrict format, float fp);
int strfroml(size_t n;
             char str[restrict n], size_t n,
             const char *restrict format, long double fp);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strfromd(), strfromf(), strfroml():</p><pre><code>    __STDC_WANT_IEC_60559_BFP_EXT__</code></pre><h2>DESCRIPTION</h2>
<p>These functions convert a floating-point value, <i>fp</i>, into a string of characters, <i>str</i>, with a configurable <i>format</i> string. At most <i>n</i> characters are stored into <i>str</i>.</p>
<p>The terminating null byte ('\0') is written if and only if <i>n</i> is sufficiently large, otherwise the written string is truncated at <i>n</i> characters.</p>
<p>The <b>strfromd</b>(), <b>strfromf</b>(), and <b>strfroml</b>() functions are equivalent to</p>

<pre>snprintf(str, n, format, fp);
</pre><p>except for the <i>format</i> string.</p> <h3>Format of the format string</h3>
<p>The <i>format</i> string must start with the character '%'. This is followed by an optional precision which starts with the period character (.), followed by an optional decimal integer. If no integer is specified after the period character, a precision of zero is used. Finally, the format string should have one of the conversion specifiers <b>a</b>, <b>A</b>, <b>e</b>, <b>E</b>, <b>f</b>, <b>F</b>, <b>g</b>, or <b>G</b>.</p>
<p>The conversion specifier is applied based on the floating-point type indicated by the function suffix. Therefore, unlike <b>snprintf</b>(), the format string does not have a length modifier character. See <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3) for a detailed description of these conversion specifiers.</p>
<p>The implementation conforms to the C99 standard on conversion of NaN and infinity values:</p>

<p>If <i>fp</i> is a NaN, +NaN, or -NaN, and <b>f</b> (or <b>a</b>, <b>e</b>, <b>g</b>) is the conversion specifier, the conversion is to &quot;nan&quot;, &quot;nan&quot;, or &quot;-nan&quot;, respectively. If <b>F</b> (or <b>A</b>, <b>E</b>, <b>G</b>) is the conversion specifier, the conversion is to &quot;NAN&quot; or &quot;-NAN&quot;.</p><p>Likewise if <i>fp</i> is infinity, it is converted to [-]inf or [-]INF.</p> <p>A malformed <i>format</i> string results in undefined behavior.</p> <h2>RETURN VALUE</h2>
<p>The <b>strfromd</b>(), <b>strfromf</b>(), and <b>strfroml</b>() functions return the number of characters that would have been written in <i>str</i> if <i>n</i> had enough space, not counting the terminating null byte. Thus, a return value of <i>n</i> or greater means that the output was truncated.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7) and the <b>POSIX Safety Concepts</b> section in GNU C Library manual.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td rowspan="3">strfromd (), strfromf (), strfroml ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>Async-signal safety</td> <td>AS-Unsafe heap</td> </tr> <tr> <td>Async-cancel safety</td> <td>AC-Unsafe mem</td> </tr>
</table>
<p>Note: these attributes are preliminary.</p> <h2>STANDARDS</h2>
<p>ISO/IEC TS 18661-1.</p> <h2>VERSIONS</h2>
<dl> 
<dt><b>strfromd</b>()</dt> 
 
<dt><b>strfromf</b>()</dt> 
 
<dt><b>strfroml</b>()</dt> 
<dd>glibc 2.25.</dd>
</dl> <h2>NOTES</h2>
<p>These functions take account of the <b>LC_NUMERIC</b> category of the current locale.</p> <h2>EXAMPLES</h2>
<p>To convert the value 12.1 as a float type to a string using decimal notation, resulting in &quot;12.100000&quot;:</p>

<pre>#define __STDC_WANT_IEC_60559_BFP_EXT__
#include &lt;stdlib.h&gt;
int ssize = 10;
char s[ssize];
strfromf(s, ssize, &quot;%f&quot;, 12.1);
</pre><p>To convert the value 12.3456 as a float type to a string using decimal notation with two digits of precision, resulting in &quot;12.35&quot;:</p>

<pre>#define __STDC_WANT_IEC_60559_BFP_EXT__
#include &lt;stdlib.h&gt;
int ssize = 10;
char s[ssize];
strfromf(s, ssize, &quot;%.2f&quot;, 12.3456);
</pre><p>To convert the value 12.345e19 as a double type to a string using scientific notation with zero digits of precision, resulting in &quot;1E+20&quot;:</p>

<pre>#define __STDC_WANT_IEC_60559_BFP_EXT__
#include &lt;stdlib.h&gt;
int ssize = 10;
char s[ssize];
strfromd(s, ssize, &quot;%.E&quot;, 12.345e19);
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-atof/">atof</a></b>(3), <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3), <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3)</p>
