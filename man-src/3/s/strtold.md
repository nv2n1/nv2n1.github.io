---
title: "strtold(3)"
name: "strtold"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtold/"
description: "strtod, strtof, strtold – string to float"
---

<p>strtod, strtof, strtold – string to float</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
double strtod(const char *restrict nptr,
              char **_Nullable restrict endptr);
float strtof(const char *restrict nptr,
              char **_Nullable restrict endptr);
long double strtold(const char *restrict nptr,
              char **_Nullable restrict endptr);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strtof(), strtold():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strtod</b>(), <b>strtof</b>(), and <b>strtold</b>() functions convert the initial portion of the string pointed to by <i>nptr</i> to <i>double</i>, <i>float</i>, and <i>long double</i> representation, respectively.</p>
<p>The expected form of the (initial portion of the) string is optional leading white space as recognized by <b><a href="/docs/linux/man/3-isspace/">isspace</a></b>(3), an optional plus ('+') or minus sign ('-') and then either (i) a decimal number, or (ii) a hexadecimal number, or (iii) an infinity, or (iv) a NAN (not-a-number).</p>
<p>A <i>decimal number</i> consists of a nonempty sequence of decimal digits possibly containing a radix character (decimal point, locale-dependent, usually '.'), optionally followed by a decimal exponent. A decimal exponent consists of an 'E' or 'e', followed by an optional plus or minus sign, followed by a nonempty sequence of decimal digits, and indicates multiplication by a power of 10.</p>
<p>A <i>hexadecimal number</i> consists of a &quot;0x&quot; or &quot;0X&quot; followed by a nonempty sequence of hexadecimal digits possibly containing a radix character, optionally followed by a binary exponent. A binary exponent consists of a 'P' or 'p', followed by an optional plus or minus sign, followed by a nonempty sequence of decimal digits, and indicates multiplication by a power of 2. At least one of radix character and binary exponent must be present.</p>
<p>An <i>infinity</i> is either &quot;INF&quot; or &quot;INFINITY&quot;, disregarding case.</p>
<p>A <i>NAN</i> is &quot;NAN&quot; (disregarding case) optionally followed by a string, <i>(n-char-sequence)</i>, where <i>n-char-sequence</i> specifies in an implementation-dependent way the type of NAN (see VERSIONS).</p> <h2>RETURN VALUE</h2>
<p>These functions return the converted value, if any.</p>
<p>If <i>endptr</i> is not NULL, a pointer to the character after the last character used in the conversion is stored in the location referenced by <i>endptr</i>.</p>
<p>If no conversion is performed, zero is returned and (unless <i>endptr</i> is null) the value of <i>nptr</i> is stored in the location referenced by <i>endptr</i>.</p>
<p>If the correct value would cause overflow, plus or minus <b>HUGE_VAL</b>, <b>HUGE_VALF</b>, or <b>HUGE_VALL</b> is returned (according to the return type and sign of the value), and <b>ERANGE</b> is stored in <i>errno</i>.</p>
<p>If the correct value would cause underflow, a value with magnitude no larger than <b>DBL_MIN</b>, <b>FLT_MIN</b>, or <b>LDBL_MIN</b> is returned and <b>ERANGE</b> is stored in <i>errno</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ERANGE</b></dt> 
<dd>Overflow or underflow occurred.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strtod (), strtof (), strtold ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>In the glibc implementation, the <i>n-char-sequence</i> that optionally follows &quot;NAN&quot; is interpreted as an integer number (with an optional '0' or '0x' prefix to select base 8 or 16) that is to be placed in the mantissa component of the returned value.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>strtod</b>()</dt> 
<dd>C89, POSIX.1-2001.</dd> 
<dt><b>strtof</b>()</dt> 
 
<dt><b>strtold</b>()</dt> 
<dd>C99, POSIX.1-2001.</dd>
</dl> <h2>CAVEATS</h2>
<p>Since 0 can legitimately be returned on both success and failure, the calling program should set <i>errno</i> to 0 before the call, and then determine if an error occurred by checking whether <i>errno</i> has a nonzero value after the call.</p> <h2>EXAMPLES</h2>
<p>See the example on the <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3) manual page; the use of the functions described in this manual page is similar.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-atof/">atof</a></b>(3), <b><a href="/docs/linux/man/3-atoi/">atoi</a></b>(3), <b><a href="/docs/linux/man/3-atol/">atol</a></b>(3), <b><a href="/docs/linux/man/3-nan/">nan</a></b>(3), <b><a href="/docs/linux/man/3-nanf/">nanf</a></b>(3), <b><a href="/docs/linux/man/3-nanl/">nanl</a></b>(3), <b><a href="/docs/linux/man/3-strfromd/">strfromd</a></b>(3), <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3), <b><a href="/docs/linux/man/3-strtoul/">strtoul</a></b>(3)</p>
