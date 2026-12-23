---
title: "wcstod(3)"
name: "wcstod"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcstod/"
description: "wcstod, wcstof, wcstold – convert a wide-character string to a double-precision number"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>wcstod, wcstof, wcstold – convert a wide-character string to a double-precision number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
double wcstod(const wchar_t *restrict nptr, wchar_t **restrict endptr);
float wcstof(const wchar_t *restrict nptr, wchar_t **restrict endptr);
long double wcstold(const wchar_t *restrict nptr,
    wchar_t **restrict endptr);</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>These functions shall convert the initial portion of the wide-character string pointed to by <i>nptr</i> to <b>double</b>, <b>float</b>, and <b>long double</b> representation, respectively. First, they shall decompose the input wide-character string into three parts:</p>
<dl> 
<dt> 1.</dt> 
<dd>An initial, possibly empty, sequence of white-space wide-character codes (as specified by <i>iswspace</i>())</dd> 
<dt> 2.</dt> 
<dd>A subject sequence interpreted as a floating-point constant or representing infinity or NaN</dd> 
<dt> 3.</dt> 
<dd>A final wide-character string of one or more unrecognized wide-character codes, including the terminating null wide-character code of the input wide-character string</dd>
</dl>
<p>Then they shall attempt to convert the subject sequence to a floating-point number, and return the result.</p>
<p>The expected form of the subject sequence is an optional <b>'+'</b> or <b>'-'</b> sign, then one of the following:</p>
<dl> 
<dt> *</dt> 
<dd>A non-empty sequence of decimal digits optionally containing a radix character; then an optional exponent part consisting of the wide character <b>'e'</b> or the wide character <b>'E'</b>, optionally followed by a <b>'+'</b> or <b>'-'</b> wide character, and then followed by one or more decimal digits</dd> 
<dt> *</dt> 
<dd>A 0x or 0X, then a non-empty sequence of hexadecimal digits optionally containing a radix character; then an optional binary exponent part consisting of the wide character <b>'p'</b> or the wide character <b>'P'</b>, optionally followed by a <b>'+'</b> or <b>'-'</b> wide character, and then followed by one or more decimal digits</dd> 
<dt> *</dt> 
<dd>One of INF or INFINITY, or any other wide string equivalent except for case</dd> 
<dt> *</dt> 
<dd>One of NAN or NAN(<i>n-wchar-sequenceopt</i>), or any other wide string ignoring case in the NAN part, where:</dd>
</dl>  <pre>n-wchar-sequence:
    digit
    nondigit
    n-wchar-sequence digit
    n-wchar-sequence nondigit</pre> <p>The subject sequence is defined as the longest initial subsequence of the input wide string, starting with the first non-white-space wide character, that is of the expected form. The subject sequence contains no wide characters if the input wide string is not of the expected form.</p>
<p>If the subject sequence has the expected form for a floating-point number, the sequence of wide characters starting with the first digit or the radix character (whichever occurs first) shall be interpreted as a floating constant according to the rules of the C language, except that the radix character shall be used in place of a period, and that if neither an exponent part nor a radix character appears in a decimal floating-point number, or if a binary exponent part does not appear in a hexadecimal floating-point number, an exponent part of the appropriate type with value zero shall be assumed to follow the last digit in the string. If the subject sequence begins with a &lt;hyphen-minus&gt;, the sequence shall be interpreted as negated. A wide-character sequence INF or INFINITY shall be interpreted as an infinity, if representable in the return type, else as if it were a floating constant that is too large for the range of the return type. A wide-character sequence NAN or NAN(<i>n-wchar-sequenceopt</i>) shall be interpreted as a quiet NaN, if supported in the return type, else as if it were a subject sequence part that does not have the expected form; the meaning of the <i>n</i>-wchar sequences is implementation-defined. A pointer to the final wide string shall be stored in the object pointed to by <i>endptr</i>, provided that <i>endptr</i> is not a null pointer.</p>
<p>If the subject sequence has the hexadecimal form and FLT_RADIX is a power of 2, the conversion shall be rounded in an implementation-defined manner.</p>
<p>The radix character shall be as defined in the current locale (category <i>LC_NUMERIC</i>). In the POSIX locale, or in a locale where the radix character is not defined, the radix character shall default to a &lt;period&gt; (<b>'.'</b>).</p>
<p>In other than the C or POSIX locale, additional locale-specific subject sequence forms may be accepted.</p>
<p>If the subject sequence is empty or does not have the expected form, no conversion shall be performed; the value of <i>nptr</i> shall be stored in the object pointed to by <i>endptr</i>, provided that <i>endptr</i> is not a null pointer.</p>
<p>These functions shall not change the setting of <i>errno</i> if successful.</p>
<p>Since 0 is returned on error and is also a valid return on success, an application wishing to check for error situations should set <i>errno</i> to 0, then call <i>wcstod</i>(), <i>wcstof</i>(), or <i>wcstold</i>(), then check <i>errno</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return the converted value. If no conversion could be performed, 0 shall be returned and <i>errno</i> may be set to <b>[EINVAL]</b>.</p>
<p>If the correct value is outside the range of representable values, ±HUGE_VAL, ±HUGE_VALF, or ±HUGE_VALL shall be returned (according to the sign of the value), and <i>errno</i> shall be set to <b>[ERANGE]</b>.</p>
<p>If the correct value would cause underflow, a value whose magnitude is no greater than the smallest normalized positive number in the return type shall be returned and <i>errno</i> set to <b>[ERANGE]</b>.</p> <h2>ERRORS</h2>
<p>The <i>wcstod</i>() function shall fail if:</p>
<dl> 
<dt><b>ERANGE</b></dt> 
<dd>The value to be returned would cause overflow or underflow.</dd>
</dl>
<p>The <i>wcstod</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>No conversion could be performed.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>If the subject sequence has the hexadecimal form and FLT_RADIX is not a power of 2, and the result is not exactly representable, the result should be one of the two numbers in the appropriate internal format that are adjacent to the hexadecimal floating source value, with the extra stipulation that the error should have a correct sign for the current rounding direction.</p>
<p>If the subject sequence has the decimal form and at most DECIMAL_DIG (defined in <i>&lt;float.h&gt;</i>) significant digits, the result should be correctly rounded. If the subject sequence <i>D</i> has the decimal form and more than DECIMAL_DIG significant digits, consider the two bounding, adjacent decimal strings <i>L</i> and <i>U</i>, both having DECIMAL_DIG significant digits, such that the values of <i>L</i>, <i>D</i>, and <i>U</i> satisfy <b>&quot;L</b>&lt;=<b>D</b>&lt;=<b>U&quot;</b>. The result should be one of the (equal or adjacent) values that would be obtained by correctly rounding <i>L</i> and <i>U</i> according to the current rounding direction, with the extra stipulation that the error with respect to <i>D</i> should have a correct sign for the current rounding direction.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>fscanf</i>()</i>, <i><i>iswspace</i>()</i>, <i><i>localeconv</i>()</i>, <i><i>setlocale</i>()</i>, <i><i>wcstol</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 7</i>, <i>Locale</i>, <i><b>&lt;float.h&gt;</b></i>, <i><b>&lt;wchar.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
