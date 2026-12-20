---
title: "printf(3)"
name: "printf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-printf/"
description: "printf, fprintf, dprintf, vprintf, vfprintf, vdprintf – formatted output conversion"
---

<p>printf, fprintf, dprintf, vprintf, vfprintf, vdprintf – formatted output conversion</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int printf(const char *restrict format, ...);
int fprintf(FILE *restrict stream,
            const char *restrict format, ...);
int dprintf(int fd,
            const char *restrict format, ...);
int vprintf(const char *restrict format, va_list ap);
int vfprintf(FILE *restrict stream,
            const char *restrict format, va_list ap);
int vdprintf(int fd,
            const char *restrict format, va_list ap);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>dprintf(), vdprintf():</p><pre><code>    Since glibc 2.10:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The functions in the <b>printf</b>() family produce output according to a <i>format</i> as described below. The functions <b>printf</b>() and <b>vprintf</b>() write output to <i>stdout</i>, the standard output stream; <b>fprintf</b>() and <b>vfprintf</b>() write output to the given output <i>stream</i>.</p>
<p>The function <b>dprintf</b>() is the same as <b>fprintf</b>() except that it outputs to a file descriptor, <i>fd</i>, instead of to a <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3) stream.</p>
<p>The functions <b>vprintf</b>(), <b>vfprintf</b>(), <b>vdprintf</b>() are equivalent to the functions <b>printf</b>(), <b>fprintf</b>(), <b>dprintf</b>(), respectively, except that they are called with a <i>va_list</i> instead of a variable number of arguments. These functions do not call the <i>va_end</i> macro. Because they invoke the <i>va_arg</i> macro, the value of <i>ap</i> is undefined after the call. See <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3).</p>
<p>All of these functions write the output under the control of a <i>format</i> string that specifies how subsequent arguments (or arguments accessed via the variable-length argument facilities of <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3)) are converted for output.</p> <h3>Format of the format string</h3>
<p>The format string is a character string, beginning and ending in its initial shift state, if any. The format string is composed of zero or more directives: ordinary characters (not <b>%</b>), which are copied unchanged to the output stream; and conversion specifications, each of which results in fetching zero or more subsequent arguments. Each conversion specification is introduced by the character <b>%</b>, and ends with a <i>conversion specifier</i>. In between there may be (in this order) zero or more <i>flags</i>, an optional minimum <i>field width</i>, an optional <i>precision</i> and an optional <i>length modifier</i>.</p>
<p>The overall syntax of a conversion specification is:</p>

<pre>%[argument$][flags][width][.precision][length modifier]conversion</pre>
<p>The arguments must correspond properly (after type promotion) with the conversion specifier. By default, the arguments are used in the order given, where each '*' (see <i>Field width</i> and <i>Precision</i> below) and each conversion specifier asks for the next argument (and it is an error if insufficiently many arguments are given). One can also specify explicitly which argument is taken, at each place where an argument is required, by writing &quot;%m$&quot; instead of '%' and &quot;*m$&quot; instead of '*', where the decimal integer <i>m</i> denotes the position in the argument list of the desired argument, indexed starting from 1. Thus,</p>

<pre>printf(&quot;%*d&quot;, width, num);
</pre>
<p>and</p>

<pre>printf(&quot;%2$*1$d&quot;, width, num);
</pre>
<p>are equivalent. The second style allows repeated references to the same argument. The C99 standard does not include the style using '$', which comes from the Single UNIX Specification. If the style using '$' is used, it must be used throughout for all conversions taking an argument and all width and precision arguments, but it may be mixed with &quot;%%&quot; formats, which do not consume an argument. There may be no gaps in the numbers of arguments specified using '$'; for example, if arguments 1 and 3 are specified, argument 2 must also be specified somewhere in the format string.</p>
<p>For some numeric conversions a radix character (&quot;decimal point&quot;) or thousands' grouping character is used. The actual character used depends on the <b>LC_NUMERIC</b> part of the locale. (See <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3).) The POSIX locale uses '.' as radix character, and does not have a grouping character. Thus,</p>

<pre>printf(&quot;%'.2f&quot;, 1234567.89);
</pre>
<p>results in &quot;1234567.89&quot; in the POSIX locale, in &quot;1234567,89&quot; in the nl_NL locale, and in &quot;1.234.567,89&quot; in the da_DK locale.</p> <h3>Flag characters</h3>
<p>The character % is followed by zero or more of the following flags:</p>
<dl> 
<dt><b>#</b></dt> 
<dd>The value should be converted to an &quot;alternate form&quot;. For <b>o</b> conversions, the first character of the output string is made zero (by prefixing a 0 if it was not zero already). For <b>x</b> and <b>X</b> conversions, a nonzero result has the string &quot;0x&quot; (or &quot;0X&quot; for <b>X</b> conversions) prepended to it. For <b>a</b>, <b>A</b>, <b>e</b>, <b>E</b>, <b>f</b>, <b>F</b>, <b>g</b>, and <b>G</b> conversions, the result will always contain a decimal point, even if no digits follow it (normally, a decimal point appears in the results of those conversions only if a digit follows). For <b>g</b> and <b>G</b> conversions, trailing zeros are not removed from the result as they would otherwise be. For <b>m</b>, if <i>errno</i> contains a valid error code, the output of <i>strerrorname_np(errno)</i> is printed; otherwise, the value stored in <i>errno</i> is printed as a decimal number. For other conversions, the result is undefined.</dd> 
<dt><b>0</b></dt> 
<dd>The value should be zero padded. For <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, <b>X</b>, <b>a</b>, <b>A</b>, <b>e</b>, <b>E</b>, <b>f</b>, <b>F</b>, <b>g</b>, and <b>G</b> conversions, the converted value is padded on the left with zeros rather than blanks. If the <b>0</b> and <b>-</b> flags both appear, the <b>0</b> flag is ignored. If a precision is given with an integer conversion (<b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, and <b>X</b>), the <b>0</b> flag is ignored. For other conversions, the behavior is undefined.</dd> 
<dt><b>-</b></dt> 
<dd>The converted value is to be left adjusted on the field boundary. (The default is right justification.) The converted value is padded on the right with blanks, rather than on the left with blanks or zeros. A <b>-</b> overrides a <b>0</b> if both are given.</dd> 
<dt><b>' '</b></dt> 
<dd>(a space) A blank should be left before a positive number (or empty string) produced by a signed conversion.</dd> 
<dt><b>+</b></dt> 
<dd>A sign (+ or -) should always be placed before a number produced by a signed conversion. By default, a sign is used only for negative numbers. A <b>+</b> overrides a space if both are used.</dd>
</dl>
<p>The five flag characters above are defined in the C99 standard. POSIX specifies one further flag character.</p>
<dl> 
<dt><b>'</b></dt> 
<dd>For decimal conversion (<b>i</b>, <b>d</b>, <b>u</b>, <b>f</b>, <b>F</b>, <b>g</b>, <b>G</b>) the output is to be grouped with thousands' grouping characters as a <i>non-monetary</i> quantity. Misleadingly, this isn't necessarily every thousand: for example Karbi (&quot;mjw_IN&quot;), groups its digits into 3 once, then 2 repeatedly. Compare <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7) <i>grouping</i> and <i>thousands_sep</i>, contrast with <i>mon_grouping</i>/<i>mon_thousands_sep</i> and <b><a href="/docs/linux/man/3-strfmon/">strfmon</a></b>(3). This is a no-op in the default &quot;C&quot; locale.</dd>
</dl>
<p>glibc 2.2 adds one further flag character.</p>
<dl> 
<dt><b>I</b></dt> 
<dd>For decimal integer conversion (<b>i</b>, <b>d</b>, <b>u</b>) the output uses the locale's alternative output digits, if any. For example, since glibc 2.2.3 this will give Arabic-Indic digits in the Persian (&quot;fa_IR&quot;) locale.</dd>
</dl> <h3>Field width</h3>
<p>An optional decimal digit string (with nonzero first digit) specifying a minimum field width. If the converted value has fewer characters than the field width, it will be padded with spaces on the left (or right, if the left-adjustment flag has been given). Instead of a decimal digit string one may write &quot;*&quot; or &quot;*m$&quot; (for some decimal integer <i>m</i>) to specify that the field width is given in the next argument, or in the <i>m</i>-th argument, respectively, which must be of type <i>int</i>. A negative field width is taken as a '-' flag followed by a positive field width. In no case does a nonexistent or small field width cause truncation of a field; if the result of a conversion is wider than the field width, the field is expanded to contain the conversion result.</p> <h3>Precision</h3>
<p>An optional precision, in the form of a period ('.') followed by an optional decimal digit string. Instead of a decimal digit string one may write &quot;*&quot; or &quot;*m$&quot; (for some decimal integer <i>m</i>) to specify that the precision is given in the next argument, or in the <i>m</i>-th argument, respectively, which must be of type <i>int</i>. If the precision is given as just '.', the precision is taken to be zero. A negative precision is taken as if the precision were omitted. This gives the minimum number of digits to appear for <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, and <b>X</b> conversions, the number of digits to appear after the radix character for <b>a</b>, <b>A</b>, <b>e</b>, <b>E</b>, <b>f</b>, and <b>F</b> conversions, the maximum number of significant digits for <b>g</b> and <b>G</b> conversions, or the maximum number of characters to be printed from a string for <b>s</b> and <b>S</b> conversions.</p> <h3>Length modifier</h3>
<p>Here, &quot;integer conversion&quot; stands for <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, or <b>X</b> conversion.</p>
<dl> 
<dt><b>hh</b></dt> 
<dd>A following integer conversion corresponds to a <i>signed char</i> or <i>unsigned char</i> argument, or a following <b>n</b> conversion corresponds to a pointer to a <i>signed char</i> argument.</dd> 
<dt><b>h</b></dt> 
<dd>A following integer conversion corresponds to a <i>short</i> or <i>unsigned short</i> argument, or a following <b>n</b> conversion corresponds to a pointer to a <i>short</i> argument.</dd> 
<dt><b>l</b></dt> 
<dd>(ell) A following integer conversion corresponds to a <i>long</i> or <i>unsigned long</i> argument, or a following <b>n</b> conversion corresponds to a pointer to a <i>long</i> argument, or a following <b>c</b> conversion corresponds to a <i>wint_t</i> argument, or a following <b>s</b> conversion corresponds to a pointer to <i>wchar_t</i> argument. On a following <b>a</b>, <b>A</b>, <b>e</b>, <b>E</b>, <b>f</b>, <b>F</b>, <b>g</b>, or <b>G</b> conversion, this length modifier is ignored (C99; not in SUSv2).</dd> 
<dt><b>ll</b></dt> 
<dd>(ell-ell). A following integer conversion corresponds to a <i>long long</i> or <i>unsigned long long</i> argument, or a following <b>n</b> conversion corresponds to a pointer to a <i>long long</i> argument.</dd> 
<dt><b>q</b></dt> 
<dd>A synonym for <b>ll</b>. This is a nonstandard extension, derived from BSD; avoid its use in new code.</dd> 
<dt><b>L</b></dt> 
<dd>A following <b>a</b>, <b>A</b>, <b>e</b>, <b>E</b>, <b>f</b>, <b>F</b>, <b>g</b>, or <b>G</b> conversion corresponds to a <i>long double</i> argument. (C99 allows %LF, but SUSv2 does not.)</dd> 
<dt><b>j</b></dt> 
<dd>A following integer conversion corresponds to an <i>intmax_t</i> or <i>uintmax_t</i> argument, or a following <b>n</b> conversion corresponds to a pointer to an <i>intmax_t</i> argument.</dd> 
<dt><b>w</b><i>N</i></dt> 
<dd>A following integer conversion corresponds to an integer of a width of <i>N</i> bits (C23).</dd> 
<dt><b>z</b></dt> 
<dd>A following integer conversion corresponds to a <i>size_t</i> or <i>ssize_t</i> argument, or a following <b>n</b> conversion corresponds to a pointer to a <i>size_t</i> argument.</dd> 
<dt><b>Z</b></dt> 
<dd>A nonstandard synonym for <b>z</b> that predates the appearance of <b>z</b>. Do not use in new code.</dd> 
<dt><b>t</b></dt> 
<dd>A following integer conversion corresponds to a <i>ptrdiff_t</i> argument, or a following <b>n</b> conversion corresponds to a pointer to a <i>ptrdiff_t</i> argument.</dd>
</dl>
<p>SUSv3 specifies all of the above, except for those modifiers explicitly noted as being nonstandard extensions. SUSv2 specified only the length modifiers <b>h</b> (in <b>hd</b>, <b>hi</b>, <b>ho</b>, <b>hx</b>, <b>hX</b>, <b>hn</b>) and <b>l</b> (in <b>ld</b>, <b>li</b>, <b>lo</b>, <b>lx</b>, <b>lX</b>, <b>ln</b>, <b>lc</b>, <b>ls</b>) and <b>L</b> (in <b>Le</b>, <b>LE</b>, <b>Lf</b>, <b>Lg</b>, <b>LG</b>).</p>
<p>As a nonstandard extension, the GNU implementations treats <b>ll</b> and <b>L</b> as synonyms, so that one can, for example, write <b>llg</b> (as a synonym for the standards-compliant <b>Lg</b>) and <b>Ld</b> (as a synonym for the standards compliant <b>lld</b>). Such usage is nonportable.</p> <h3>Conversion specifiers</h3>
<p>A character that specifies the type of conversion to be applied. The conversion specifiers and their meanings are:</p>
<dl> 
<dt><b>d</b>, <b>i</b></dt> 
<dd>The <i>int</i> argument is converted to signed decimal notation. The precision, if any, gives the minimum number of digits that must appear; if the converted value requires fewer digits, it is padded on the left with zeros. The default precision is 1. When 0 is printed with an explicit precision 0, the output is empty.</dd> 
<dt><b>o</b>, <b>u</b>, <b>x</b>, <b>X</b></dt> 
<dd>The <i>unsigned int</i> argument is converted to unsigned octal (<b>o</b>), unsigned decimal (<b>u</b>), or unsigned hexadecimal (<b>x</b> and <b>X</b>) notation. The letters <b>abcdef</b> are used for <b>x</b> conversions; the letters <b>ABCDEF</b> are used for <b>X</b> conversions. The precision, if any, gives the minimum number of digits that must appear; if the converted value requires fewer digits, it is padded on the left with zeros. The default precision is 1. When 0 is printed with an explicit precision 0, the output is empty.</dd> 
<dt><b>e</b>, <b>E</b></dt> 
<dd>The <i>double</i> argument is rounded and converted in the style [-]d<b>.</b>ddd<b>e</b>±dd where there is one digit (which is nonzero if the argument is nonzero) before the decimal-point character and the number of digits after it is equal to the precision; if the precision is missing, it is taken as 6; if the precision is zero, no decimal-point character appears. An <b>E</b> conversion uses the letter <b>E</b> (rather than <b>e</b>) to introduce the exponent. The exponent always contains at least two digits; if the value is zero, the exponent is 00.</dd> 
<dt><b>f</b>, <b>F</b></dt> 
<dd>The <i>double</i> argument is rounded and converted to decimal notation in the style [-]ddd<b>.</b>ddd, where the number of digits after the decimal-point character is equal to the precision specification. If the precision is missing, it is taken as 6; if the precision is explicitly zero, no decimal-point character appears. If a decimal point appears, at least one digit appears before it.</dd>
</dl>
<dl> 
 
<dd>(SUSv2 does not know about <b>F</b> and says that character string representations for infinity and NaN may be made available. SUSv3 adds a specification for <b>F</b>. The C99 standard specifies &quot;[-]inf&quot; or &quot;[-]infinity&quot; for infinity, and a string starting with &quot;nan&quot; for NaN, in the case of <b>f</b> conversion, and &quot;[-]INF&quot; or &quot;[-]INFINITY&quot; or &quot;NAN&quot; in the case of <b>F</b> conversion.)</dd>
</dl>
<dl> 
<dt><b>g</b>, <b>G</b></dt> 
<dd>The <i>double</i> argument is converted in style <b>f</b> or <b>e</b> (or <b>F</b> or <b>E</b> for <b>G</b> conversions). The precision specifies the number of significant digits. If the precision is missing, 6 digits are given; if the precision is zero, it is treated as 1. Style <b>e</b> is used if the exponent from its conversion is less than -4 or greater than or equal to the precision. Trailing zeros are removed from the fractional part of the result; a decimal point appears only if it is followed by at least one digit.</dd> 
<dt><b>a</b>, <b>A</b></dt> 
<dd>(C99; not in SUSv2, but added in SUSv3) For <b>a</b> conversion, the <i>double</i> argument is converted to hexadecimal notation (using the letters abcdef) in the style [-]<b>0x</b>h<b>.</b>hhhh<b>p</b>±d; for <b>A</b> conversion the prefix <b>0X</b>, the letters ABCDEF, and the exponent separator <b>P</b> is used. There is one hexadecimal digit before the radix point, and the number of digits after it is equal to the precision. The default precision suffices for an exact representation of the value if an exact representation in base 2 exists and otherwise is sufficiently large to distinguish values of type <i>double</i>. The digit before the radix point is unspecified for nonnormalized numbers, and nonzero but otherwise unspecified for normalized numbers. The exponent, <i>d</i>, is the appropriate exponent of 2 expressed as a decimal integer; it always contains at least one digit; if the value is zero, the exponent is 0.</dd> 
<dt><b>c</b></dt> 
<dd>If no <b>l</b> modifier is present, the <i>int</i> argument is converted to an <i>unsigned char</i>, and the resulting character is written. If an <b>l</b> modifier is present, the <i>wint_t</i> (wide character) argument is converted to a multibyte sequence by a call to the <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3) function, with a conversion state starting in the initial state, and the resulting multibyte string is written.</dd> 
<dt><b>s</b></dt> 
<dd>If no <b>l</b> modifier is present: the <i>const char *</i> argument is expected to be a pointer to an array of character type (pointer to a string). Characters from the array are written up to (but not including) a terminating null byte ('\0'); if a precision is specified, no more than the number specified are written. If a precision is given, no null byte need be present; if the precision is not specified, or is greater than the size of the array, the array must contain a terminating null byte.</dd>
</dl>
<dl> 
 
<dd>If an <b>l</b> modifier is present: the <i>const wchar_t *</i> argument is expected to be a pointer to an array of wide characters. Wide characters from the array are converted to multibyte characters (each by a call to the <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3) function, with a conversion state starting in the initial state before the first wide character), up to and including a terminating null wide character. The resulting multibyte characters are written up to (but not including) the terminating null byte. If a precision is specified, no more bytes than the number specified are written, but no partial multibyte characters are written. Note that the precision determines the number of <i>bytes</i> written, not the number of <i>wide characters</i> or <i>screen positions</i>. The array must contain a terminating null wide character, unless a precision is given and it is so small that the number of bytes written exceeds it before the end of the array is reached.</dd>
</dl>
<dl> 
<dt><b>C</b></dt> 
<dd>(Not in C99 or C11, but in SUSv2, SUSv3, and SUSv4.) Synonym for <b>lc</b>. Don't use.</dd> 
<dt><b>S</b></dt> 
<dd>(Not in C99 or C11, but in SUSv2, SUSv3, and SUSv4.) Synonym for <b>ls</b>. Don't use.</dd> 
<dt><b>p</b></dt> 
<dd>The <i>void *</i> pointer argument is printed in hexadecimal (as if by <b>%#x</b> or <b>%#lx</b>).</dd> 
<dt><b>n</b></dt> 
<dd>The number of characters written so far is stored into the integer pointed to by the corresponding argument. That argument shall be an <i>int *</i>, or variant whose size matches the (optionally) supplied integer length modifier. No argument is converted. (This specifier is not supported by the bionic C library.) The behavior is undefined if the conversion specification includes any flags, a field width, or a precision.</dd> 
<dt><b>m</b></dt> 
<dd>(glibc extension; supported by uClibc and musl, and on Android from API level 29.) Print output of <i>strerror(errno)</i> (or <i>strerrorname_np(errno)</i> in the alternate form). No argument is required.</dd> 
<dt><b>%</b></dt> 
<dd>A '%' is written. No argument is converted. The complete conversion specification is '%%'.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful return, these functions return the number of bytes printed (excluding the null byte used to end output to strings).</p>
<p>On error, a negative value is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-write/">write</a></b>(2) and <b><a href="/docs/linux/man/3-putwc/">putwc</a></b>(3). In addition, the following error may occur:</p>
<dl> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The value to be returned is greater than <b>INT_MAX</b>.</dd>
</dl>
<p>The <b>dprintf</b>() function may fail additionally if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fd</i> argument is not a valid file descriptor.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>printf (), fprintf (), vprintf (), vfprintf ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>fprintf</b>()</dt> 
<dd></dd> 
<dt><b>printf</b>()</dt> 
<dd></dd> 
<dt><b>vprintf</b>()</dt> 
<dd></dd> 
<dt><b>vfprintf</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>dprintf</b>()</dt> 
<dd></dd> 
<dt><b>vdprintf</b>()</dt> 
<dd>GNU, POSIX.1-2008.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>fprintf</b>()</dt> 
<dd></dd> 
<dt><b>printf</b>()</dt> 
<dd></dd> 
<dt><b>vprintf</b>()</dt> 
<dd></dd> 
<dt><b>vfprintf</b>()</dt> 
<dd>C89, POSIX.1-2001.</dd> 
<dt><b>dprintf</b>()</dt> 
<dd></dd> 
<dt><b>vdprintf</b>()</dt> 
<dd>GNU, POSIX.1-2008.</dd>
</dl>
<p>Issue 4 of the X/Open Portability Guide (SUSv1, 1994) adds <b>'</b>.</p>
<p>glibc 2.1 adds length modifiers <b>hh</b>, <b>j</b>, <b>t</b>, and <b>z</b> and conversion characters <b>a</b> and <b>A</b>.</p>
<p>glibc 2.2 adds the conversion character <b>F</b> with C99 semantics, and the flag character <b>I</b>.</p>
<p>glibc 2.35 gives a meaning to the alternate form (<b>#</b>) of the <b>m</b> conversion specifier, that is <i>%#m</i>.</p> <h2>BUGS</h2>
<p>Code such as <b>printf(</b><i>foo</i><b>);</b> often indicates a bug, since <i>foo</i> may contain a % character. If <i>foo</i> comes from untrusted user input, it may contain <b>%n</b>, causing the <b>printf</b>() call to write to memory and creating a security hole.</p> <h2>EXAMPLES</h2>
<p>To print <i>Pi</i> to five decimal places:</p>

<pre>#include &lt;math.h&gt;
#include &lt;stdio.h&gt;
fprintf(stdout, &quot;pi = %.5f\n&quot;, 4 * atan(1.0));
</pre>
<p>To print a date and time in the form &quot;Sunday, July 3, 10:02&quot;, where <i>weekday</i> and <i>month</i> are pointers to strings:</p>

<pre>#include &lt;stdio.h&gt;
fprintf(stdout, &quot;%s, %s %d, %.2d:%.2d\n&quot;,
        weekday, month, day, hour, min);
</pre>
<p>Many countries use the day-month-year order. Hence, an internationalized version must be able to print the arguments in an order specified by the format:</p>

<pre>#include &lt;stdio.h&gt;
fprintf(stdout, format,
        weekday, month, day, hour, min);
</pre>
<p>where <i>format</i> depends on locale, and may permute the arguments. With the value:</p>

<pre>&quot;%1$s, %3$d. %2$s, %4$d:%5$.2d\n&quot;
</pre>
<p>one might obtain &quot;Sonntag, 3. Juli, 10:02&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-printf/">printf</a></b>(1), <b><a href="/docs/linux/man/3-asprintf/">asprintf</a></b>(3), <b><a href="/docs/linux/man/3-puts/">puts</a></b>(3), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3), <b><a href="/docs/linux/man/3-strfromd/">strfromd</a></b>(3), <b><a href="/docs/linux/man/3-wcrtomb/">wcrtomb</a></b>(3), <b><a href="/docs/linux/man/3-wprintf/">wprintf</a></b>(3), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5)</p>
