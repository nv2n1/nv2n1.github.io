---
title: "strtoll(3)"
name: "strtoll"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtoll/"
description: "strtol, strtoll, strtoq – string to long int"
---

<p>strtol, strtoll, strtoq – string to long int</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
long strtol(const char *restrict nptr,
            char **_Nullable restrict endptr, int base);
long long strtoll(const char *restrict nptr,
            char **_Nullable restrict endptr, int base);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>strtoll():</p><pre><code>    _ISOC99_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strtol</b>() function converts the initial part of the string in <i>nptr</i> to a long integer value according to the given <i>base</i>, which must be between 2 and 36 inclusive, or be the special value 0.</p>
<p>The string may begin with an arbitrary amount of white space (as determined by <b><a href="/docs/linux/man/3-isspace/">isspace</a></b>(3)) followed by a single optional '+' or '-' sign. If <i>base</i> is zero or 16, the string may then include a &quot;0x&quot; or &quot;0X&quot; prefix, and the number will be read in base 16; if <i>base</i> is zero or 2, the string may then include a &quot;0b&quot; or &quot;0B&quot; prefix, and the number will be read in base 2; otherwise, a zero <i>base</i> is taken as 10 (decimal) unless the next character is '0', in which case it is taken as 8 (octal).</p>
<p>The remainder of the string is converted to a <i>long</i> value in the obvious manner, stopping at the first character which is not a valid digit in the given base. (In bases above 10, the letter 'A' in either uppercase or lowercase represents 10, 'B' represents 11, and so forth, with 'Z' representing 35.)</p>
<p>If <i>endptr</i> is not NULL, and the <i>base</i> is supported, <b>strtol</b>() stores the address of the first invalid character in <i>*endptr</i>. If there were no digits at all, <b>strtol</b>() stores the original value of <i>nptr</i> in <i>*endptr</i> (and returns 0). In particular, if <i>*nptr</i> is not '\0' but <i>**endptr</i> is '\0' on return, the entire string is valid.</p>
<p>The <b>strtoll</b>() function works just like the <b>strtol</b>() function but returns a <i>long long</i> integer value.</p> <h2>RETURN VALUE</h2>
<p>The <b>strtol</b>() function returns the result of the conversion, unless the value would underflow or overflow. If an underflow occurs, <b>strtol</b>() returns <b>LONG_MIN</b>. If an overflow occurs, <b>strtol</b>() returns <b>LONG_MAX</b>. In both cases, <i>errno</i> is set to <b>ERANGE</b>. Precisely the same holds for <b>strtoll</b>() (with <b>LLONG_MIN</b> and <b>LLONG_MAX</b> instead of <b>LONG_MIN</b> and <b>LONG_MAX</b>).</p> <h2>ERRORS</h2>
<p>This function does not modify <i>errno</i> on success.</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>(not in C99) The given <i>base</i> contains an unsupported value.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The resulting value was out of range.</dd>
</dl>
<p>The implementation may also set <i>errno</i> to <b>EINVAL</b> in case no conversion was performed (no digits seen, and 0 returned).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strtol (), strtoll (), strtoq ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>According to POSIX.1, in locales other than &quot;C&quot; and &quot;POSIX&quot;, these functions may accept other, implementation-defined numeric strings.</p>
<p>BSD also has</p>

<pre><b>quad_t strtoq(const char *</b><i>nptr</i><b>, char **</b><i>endptr</i><b>, int </b><i>base</i><b>);</b>
</pre><p>with completely analogous definition. Depending on the wordsize of the current architecture, this may be equivalent to <b>strtoll</b>() or to <b>strtol</b>().</p> <h2>STANDARDS</h2>
<p>C23, POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>strtol</b>()</dt> 
<dd>POSIX.1-2001, C89, SVr4, 4.3BSD.</dd> 
<dt><b>strtoll</b>()</dt> 
<dd>POSIX.1-2001, C99.</dd> 
<dt>&quot;0b&quot;, &quot;0B&quot;</dt> 
<dd>C23. glibc 2.38. (Not in POSIX.)</dd>
</dl> <h2>CAVEATS</h2> <h3>Range checks</h3>
<p>Since <b>strtol</b>() can legitimately return 0, <b>LONG_MAX</b>, or <b>LONG_MIN</b> (<b>LLONG_MAX</b> or <b>LLONG_MIN</b> for <b>strtoll</b>()) on both success and failure, the calling program should set <i>errno</i> to 0 before the call, and then determine if an error occurred by checking whether <i>errno == ERANGE</i> after the call.</p>

<pre>errno = 0;
n = strtol(s, &amp;end, base);
if (end == s)
	goto no_number;
if ((errno == ERANGE &amp;&amp; n == _Minof(long)) || n &lt; min)
	goto too_low;
if ((errno == ERANGE &amp;&amp; n == _Maxof(long)) || n &gt; max)
	goto too_high;
</pre><h3>base</h3>
<p>If the <i>base</i> needs to be tested, it should be tested in a call where the string is known to succeed. Otherwise, it's impossible to portably differentiate the errors.</p>

<pre>errno = 0;
strtol(&quot;0&quot;, NULL, base);
if (errno == EINVAL)
    goto unsupported_base;
</pre><h2>BUGS</h2> <h3>White space</h3>
<p>These functions silently accept leading white space. To reject white space, call <b><a href="/docs/linux/man/3-isspace/">isspace</a></b>(3) before <b>strtol</b>().</p> <h2>EXAMPLES</h2>
<p>The program shown below demonstrates the use of <b>strtol</b>(). The first command-line argument specifies a string from which <b>strtol</b>() should parse a number. The second (optional) argument specifies the base to be used for the conversion. (This argument is converted to numeric form using <b><a href="/docs/linux/man/3-atoi/">atoi</a></b>(3), a function that performs no error checking and has a simpler interface than <b>strtol</b>().) Some examples of the results produced by this program are the following:</p>

<pre>$<b> ./a.out 123</b>
strtol() returned 123
$<b> ./a.out '    123'</b>
strtol() returned 123
$<b> ./a.out 123abc</b>
strtol() returned 123
Further characters after number: &quot;abc&quot;
$<b> ./a.out 123abc 55</b>
strtol: Invalid argument
$<b> ./a.out ''</b>
No digits were found
$<b> ./a.out 4000000000</b>
strtol: Numerical result out of range
</pre><h3>Program source</h3>

<pre>#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    int base;
    char *endptr, *str;
    long val;
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s str [base]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    str = argv[1];
    base = (argc &gt; 2) ? atoi(argv[2]) : 0;
    errno = 0;    /* To distinguish success/failure after call */
    strtol(&quot;0&quot;, NULL, base);
    if (errno == EINVAL) {
        perror(&quot;strtol&quot;);
        exit(EXIT_FAILURE);
    }
    errno = 0;    /* To distinguish success/failure after call */
    val = strtol(str, &amp;endptr, base);
    /* Check for various possible errors.  */
    if (errno == ERANGE) {
        perror(&quot;strtol&quot;);
        exit(EXIT_FAILURE);
    }
    if (endptr == str) {
        fprintf(stderr, &quot;No digits were found\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* If we got here, strtol() successfully parsed a number.  */
    printf(&quot;strtol() returned %ld\n&quot;, val);
    if (*endptr != '\0')        /* Not necessarily an error.  */
        printf(&quot;Further characters after number: \&quot;%s\&quot;\n&quot;, endptr);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-atof/">atof</a></b>(3), <b><a href="/docs/linux/man/3-atoi/">atoi</a></b>(3), <b><a href="/docs/linux/man/3-atol/">atol</a></b>(3), <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3), <b><a href="/docs/linux/man/3-strtoimax/">strtoimax</a></b>(3), <b><a href="/docs/linux/man/3-strtoul/">strtoul</a></b>(3)</p>
