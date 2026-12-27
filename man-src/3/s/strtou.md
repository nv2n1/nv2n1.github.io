---
title: "strtou(3)"
name: "strtou"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strtou/"
description: "strtou – convert a string value to an uintmax_t integer"
---

<p><code>strtou</code> – convert a string value to an uintmax_t integer</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;inttypes.h&gt; (See libbsd(7) for include usage.)
uintmax_t
strtou(const char * restrict nptr, char ** restrict endptr, int base, uintmax_t lo, uintmax_t hi, int *rstatus);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>strtou</code>() function converts the string in <var>nptr</var> to an <var>uintmax_t</var> value. The <code>strtou</code>() function uses internally <a href="/docs/linux/man/3-strtoumax/">strtoumax</a>(3) and ensures that the result is always in the range [ <var>lo ..</var> <var>hi</var> ]. In addition it always places <code>0</code> on success or a conversion status in the <var>rstatus</var> argument, avoiding the <code>errno</code> gymnastics the other functions require. The <var>rstatus</var> argument can be <code>NULL</code> if conversion status is to be ignored.</p>
<p>The string may begin with an arbitrary amount of white space (as determined by <a href="/docs/linux/man/3-isspace/">isspace</a>(3)) followed by a single optional ‘<code>+</code>’ or ‘<code>-</code>’ sign. If <var>base</var> is zero or 16, the string may then include a ‘<code>0x</code>’ or ‘<code>0X</code>’ prefix, and the number will be read in base 16; otherwise, a zero <var>base</var> is taken as 10 (decimal) unless the next character is ‘<code>0</code>’, in which case it is taken as 8 (octal).</p>
<p>The remainder of the string is converted to an <i>uintmax_t</i> value in the obvious manner, stopping at the end of the string or at the first character which is not a valid digit in the given base. (In bases above 10, the letter ‘<code>A</code>’ in either upper or lower case represents 10, ‘<code>B</code>’ represents 11, and so forth, with ‘<code>Z</code>’ representing 35.)</p>
<p>If <var>endptr</var> is non-nil, <code>strtou</code>() stores the address of the first invalid character in <var>*endptr</var>. If there were no digits at all, however, <code>strtou</code>() stores the original value of <var>nptr</var> in <var>*endptr</var>. (Thus, if <var>*nptr</var> is not ‘<code>\0</code>’ but <var>**endptr</var> is ‘<code>\0</code>’ on return, the entire string was valid.)</p> <h2>RETURN VALUES</h2>
<p>The <code>strtou</code>() function always returns the closest value in the range specified by the <var>lo</var> and <var>hi</var> arguments.</p>
<p>The <var>errno</var> value is guaranteed to be left unchanged.</p>
<p>Errors are stored as the conversion status in the <var>rstatus</var> argument.</p> <h2>EXAMPLES</h2>
<p>The following example will always return a number in <code>[1..99]</code> range no matter what the input is, and warn if the conversion failed.</p> <pre>int e;
uintmax_t lval = strtou(buf, NULL, 0, 1, 99, &amp;e);
if (e)
	warnc(e, &quot;conversion of `%s' to a number failed, using %ju&quot;,
	    buf, lval);</pre> <h2>ERRORS</h2>
<dl> 
<dt>[<code>ECANCELED</code>]</dt> 
<dd>The string did not contain any characters that were converted.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>base</var> is not between 2 and 36 and does not contain the special value 0.</dd> 
<dt>[<code>ENOTSUP</code>]</dt> 
<dd>The string contained non-numeric characters that did not get converted. In this case, <var>endptr</var> points to the first unconverted character.</dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>The given string was out of range; the value converted has been clamped; or the range given was invalid, i.e. <var>lo</var> &gt; <var>hi</var>.</dd>
</dl>
<p>The range check is more important than the unconverted characters check, and it is performed first. If a program needs to know if there were unconverted characters when an out of range number has been provided, it needs to supply and test <var>endptr.</var></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-atof/">atof</a>(3), <a href="/docs/linux/man/3-atoi/">atoi</a>(3), <a href="/docs/linux/man/3-atol/">atol</a>(3), <a href="/docs/linux/man/3-atoll/">atoll</a>(3), <a href="/docs/linux/man/3-strtod/">strtod</a>(3), strtoi(3bsd), <a href="/docs/linux/man/3-strtoimax/">strtoimax</a>(3), <a href="/docs/linux/man/3-strtol/">strtol</a>(3), <a href="/docs/linux/man/3-strtoll/">strtoll</a>(3), <a href="/docs/linux/man/3-strtoul/">strtoul</a>(3), <a href="/docs/linux/man/3-strtoull/">strtoull</a>(3), <a href="/docs/linux/man/3-strtoumax/">strtoumax</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>strtou</code>() function is a NetBSD extension.</p> <h2>HISTORY</h2>
<p>The <code>strtou</code>() function first appeared in NetBSD 7.0. OpenBSD introduced the <a href="/docs/linux/man/3-strtonum/">strtonum</a>(3bsd) function for the same purpose, but the interface makes it impossible to properly differentiate illegal returns.</p> <h2>BUGS</h2>
<p>Ignores the current locale.</p>
