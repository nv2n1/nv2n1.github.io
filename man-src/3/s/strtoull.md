---
title: "strtoull(3)"
name: "strtoull"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtoull/"
description: "strtoul, strtoull, strtouq – string to unsigned long int"
---

<p>strtoul, strtoull, strtouq – string to unsigned long int</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
unsigned long strtoul(const char *restrict nptr,
                      char **_Nullable restrict endptr, int base);
unsigned long long strtoull(const char *restrict nptr,
                      char **_Nullable restrict endptr, int base);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strtoull():</p><pre><code>    _ISOC99_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strtoul</b>() function converts the initial part of the string in <i>nptr</i> to an <i>unsigned long</i> value according to the given <i>base</i>, which must be between 2 and 36 inclusive, or be the special value 0.</p>
<p>The string may begin with an arbitrary amount of white space (as determined by <b><a href="/docs/linux/man/3-isspace/">isspace</a></b>(3)) followed by a single optional '+' or '-' sign. If <i>base</i> is zero or 16, the string may then include a &quot;0x&quot; or &quot;0X&quot; prefix, and the number will be read in base 16; if <i>base</i> is zero or 2, the string may then include a &quot;0b&quot; or &quot;0B&quot; prefix, and the number will be read in base 2; otherwise, a zero <i>base</i> is taken as 10 (decimal) unless the next character is '0', in which case it is taken as 8 (octal).</p>
<p>The remainder of the string is converted to an <i>unsigned long</i> value in the obvious manner, stopping at the first character which is not a valid digit in the given base. (In bases above 10, the letter 'A' in either uppercase or lowercase represents 10, 'B' represents 11, and so forth, with 'Z' representing 35.)</p>
<p>If <i>endptr</i> is not NULL, and the <i>base</i> is supported, <b>strtoul</b>() stores the address of the first invalid character in <i>*endptr</i>. If there were no digits at all, <b>strtoul</b>() stores the original value of <i>nptr</i> in <i>*endptr</i> (and returns 0). In particular, if <i>*nptr</i> is not '\0' but <i>**endptr</i> is '\0' on return, the entire string is valid.</p>
<p>The <b>strtoull</b>() function works just like the <b>strtoul</b>() function but returns an <i>unsigned long long</i> value.</p> <h2>RETURN VALUE</h2>
<p>The <b>strtoul</b>() function returns either the result of the conversion, or, if there was a leading minus sign, the negation of the result of the conversion represented as an unsigned value, unless the original (nonnegated) value would overflow; in the latter case, <b>strtoul</b>() returns <b>ULONG_MAX</b> and sets <i>errno</i> to <b>ERANGE</b>. Precisely the same holds for <b>strtoull</b>() (with <b>ULLONG_MAX</b> instead of <b>ULONG_MAX</b>).</p> <h2>ERRORS</h2>
<p>This function does not modify <i>errno</i> on success.</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>(not in C99) The given <i>base</i> contains an unsupported value.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The resulting value was out of range.</dd>
</dl>
<p>The implementation may also set <i>errno</i> to <b>EINVAL</b> in case no conversion was performed (no digits seen, and 0 returned).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strtoul (), strtoull (), strtouq ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>In locales other than the &quot;C&quot; locale, other strings may be accepted. (For example, the thousands separator of the current locale may be supported.)</p>
<p>BSD also has</p>

<pre><b>u_quad_t strtouq(const char *</b><i>nptr</i><b>, char **</b><i>endptr</i><b>, int </b><i>base</i><b>);</b>
</pre><p>with completely analogous definition. Depending on the wordsize of the current architecture, this may be equivalent to <b>strtoull</b>() or to <b>strtoul</b>().</p> <h2>STANDARDS</h2>
<p>C23, POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>strtoul</b>()</dt> 
<dd>POSIX.1-2001, C89, SVr4.</dd> 
<dt><b>strtoull</b>()</dt> 
<dd>POSIX.1-2001, C99.</dd> 
<dt>&quot;0b&quot;, &quot;0B&quot;</dt> 
<dd>C23. glibc 2.38. (Not in POSIX.)</dd>
</dl> <h2>CAVEATS</h2>
<p>Since <b>strtoul</b>() can legitimately return 0 or <b>ULONG_MAX</b> (<b>ULLONG_MAX</b> for <b>strtoull</b>()) on both success and failure, the calling program should set <i>errno</i> to 0 before the call, and then determine if an error occurred by checking whether <i>errno</i> has a nonzero value after the call.</p> <h2>BUGS</h2> <h3>Signed numbers</h3>
<p>Some negative values are considered valid input and are silently converted to <i>unsigned long</i>.</p> <h3>White space</h3>
<p>These functions silently accept leading whitespace.</p> <h3>isalnum(3)</h3>
<p>To reject white space and/or a sign, call <b><a href="/docs/linux/man/3-isalnum/">isalnum</a></b>(3) before <b>strtoul</b>().</p> <h2>EXAMPLES</h2>
<p>See the example on the <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3) manual page; the use of the functions described in this manual page is similar.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-a64l/">a64l</a></b>(3), <b><a href="/docs/linux/man/3-atof/">atof</a></b>(3), <b><a href="/docs/linux/man/3-atoi/">atoi</a></b>(3), <b><a href="/docs/linux/man/3-atol/">atol</a></b>(3), <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3), <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3), <b><a href="/docs/linux/man/3-strtoumax/">strtoumax</a></b>(3)</p>
