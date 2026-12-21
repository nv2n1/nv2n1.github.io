---

title: "vsscanf(3)"
name: "vsscanf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vsscanf/"
description: "sscanf, vsscanf – input string format conversion"
---

<p>sscanf, vsscanf – input string format conversion</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int sscanf(const char *restrict str,
           const char *restrict format, ...);
#include &lt;stdarg.h&gt;
int vsscanf(const char *restrict str,
           const char *restrict format, va_list ap);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>vsscanf():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sscanf</b>() family of functions scans formatted input according to <i>format</i> as described below. This format may contain <i>conversion specifications</i>; the results from such conversions, if any, are stored in the locations pointed to by the <i>pointer</i> arguments that follow <i>format</i>. Each <i>pointer</i> argument must be of a type that is appropriate for the value returned by the corresponding conversion specification.</p>
<p>If the number of conversion specifications in <i>format</i> exceeds the number of <i>pointer</i> arguments, the results are undefined. If the number of <i>pointer</i> arguments exceeds the number of conversion specifications, then the excess <i>pointer</i> arguments are evaluated, but are otherwise ignored.</p>
<p><b>sscanf</b>() These functions read their input from the string pointed to by <i>str</i>.</p>
<p>The <b>vsscanf</b>() function is analogous to <b><a href="/docs/linux/man/3-vsprintf/">vsprintf</a></b>(3).</p>
<p>The <i>format</i> string consists of a sequence of <i>directives</i> which describe how to process the sequence of input characters. If processing of a directive fails, no further input is read, and <b>sscanf</b>() returns. A &quot;failure&quot; can be either of the following: <i>input failure</i>, meaning that input characters were unavailable, or <i>matching failure</i>, meaning that the input was inappropriate (see below).</p>
<p>A directive is one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>A sequence of white-space characters (space, tab, newline, etc.; see <b><a href="/docs/linux/man/3-isspace/">isspace</a></b>(3)). This directive matches any amount of white space, including none, in the input.</dd> 
<dt>•</dt> 
<dd>An ordinary character (i.e., one other than white space or '%'). This character must exactly match the next character of input.</dd> 
<dt>•</dt> 
<dd>A conversion specification, which commences with a '%' (percent) character. A sequence of characters from the input is converted according to this specification, and the result is placed in the corresponding <i>pointer</i> argument. If the next item of input does not match the conversion specification, the conversion fails—this is a <i>matching failure</i>.</dd>
</dl>
<p>Each <i>conversion specification</i> in <i>format</i> begins with either the character '%' or the character sequence &quot;<b>%</b><i>n</i><b>$</b>&quot; (see below for the distinction) followed by:</p>
<dl> 
<dt>•</dt> 
<dd>An optional '*' assignment-suppression character: <b>sscanf</b>() reads input as directed by the conversion specification, but discards the input. No corresponding <i>pointer</i> argument is required, and this specification is not included in the count of successful assignments returned by <b>sscanf</b>().</dd> 
<dt>•</dt> 
<dd>For decimal conversions, an optional quote character ('). This specifies that the input number may include thousands' separators as defined by the <b>LC_NUMERIC</b> category of the current locale. (See <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3).) The quote character may precede or follow the '*' assignment-suppression character.</dd> 
<dt>•</dt> 
<dd>An optional 'm' character. This is used with string conversions (<i>%s</i>, <i>%c</i>, <i>%[</i>), and relieves the caller of the need to allocate a corresponding buffer to hold the input: instead, <b>sscanf</b>() allocates a buffer of sufficient size, and assigns the address of this buffer to the corresponding <i>pointer</i> argument, which should be a pointer to a <i>char *</i> variable (this variable does not need to be initialized before the call). The caller should subsequently <b><a href="/docs/linux/man/3-free/">free</a></b>(3) this buffer when it is no longer required.</dd> 
<dt>•</dt> 
<dd>An optional decimal integer which specifies the <i>maximum field width</i>. Reading of characters stops either when this maximum is reached or when a nonmatching character is found, whichever happens first. Most conversions discard initial white space characters (the exceptions are noted below), and these discarded characters don't count toward the maximum field width. String input conversions store a terminating null byte ('\0') to mark the end of the input; the maximum field width does not include this terminator. Some conversions require exactly the number of characters specified in the maximum field width, or they fail.</dd> 
<dt>•</dt> 
<dd>An optional <i>type modifier character</i>. For example, the <b>l</b> type modifier is used with integer conversions such as <b>%d</b> to specify that the corresponding <i>pointer</i> argument refers to a <i>long</i> rather than a pointer to an <i>int</i>.</dd> 
<dt>•</dt> 
<dd>A <i>conversion specifier</i> that specifies the type of input conversion to be performed.</dd>
</dl>
<p>The conversion specifications in <i>format</i> are of two forms, either beginning with '%' or beginning with &quot;<b>%</b><i>n</i><b>$</b>&quot;. The two forms should not be mixed in the same <i>format</i> string, except that a string containing &quot;<b>%</b><i>n</i><b>$</b>&quot; specifications can include <b>%%</b> and <b>%*</b>. If <i>format</i> contains '%' specifications, then these correspond in order with successive <i>pointer</i> arguments. In the &quot;<b>%</b><i>n</i><b>$</b>&quot; form (which is specified in POSIX.1-2001, but not C99), <i>n</i> is a decimal integer that specifies that the converted input should be placed in the location referred to by the <i>n</i>-th <i>pointer</i> argument following <i>format</i>.</p> <h3>Conversions</h3>
<p>The following <i>type modifier characters</i> can appear in a conversion specification:</p>
<dl> 
<dt><b>h</b></dt> 
<dd>Indicates that the conversion will be one of <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, <b>X</b>, or <b>n</b>, and the next pointer is a pointer to a <i>short</i> or <i>unsigned short</i> (rather than <i>int</i>).</dd> 
<dt><b>hh</b></dt> 
<dd>As for <b>h</b>, but the next pointer is a pointer to a <i>signed char</i> or <i>unsigned char</i>.</dd> 
<dt><b>j</b></dt> 
<dd>As for <b>h</b>, but the next pointer is a pointer to an <i>intmax_t</i> or a <i>uintmax_t</i>. This modifier was introduced in C99.</dd> 
<dt><b>l</b></dt> 
<dd>Indicates either that the conversion will be one of <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, <b>X</b>, or <b>n</b>, and the next pointer is a pointer to a <i>long</i> or <i>unsigned long</i> (rather than <i>int</i>), or that the conversion will be one of <b>e</b>, <b>f</b>, or <b>g</b>, and the next pointer is a pointer to <i>double</i> (rather than <i>float</i>). If used with <b>%c</b> or <b>%s</b>, the corresponding parameter is considered as a pointer to a wide character or wide-character string respectively.</dd> 
<dt><b>ll</b></dt> 
<dd>(ell-ell) Indicates that the conversion will be one of <b>b</b>, <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, <b>X</b>, or <b>n</b>, and the next pointer is a pointer to a <i>long long</i> or <i>unsigned long long</i> (rather than <i>int</i>).</dd> 
<dt><b>L</b></dt> 
<dd>Indicates that the conversion will be either <b>e</b>, <b>f</b>, or <b>g</b>, and the next pointer is a pointer to <i>long double</i> or (as a GNU extension) the conversion will be <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, or <b>x</b>, and the next pointer is a pointer to <i>long long</i>.</dd> 
<dt><b>q</b></dt> 
<dd>equivalent to <b>L</b>. This specifier does not exist in ANSI C.</dd> 
<dt><b>t</b></dt> 
<dd>As for <b>h</b>, but the next pointer is a pointer to a <i>ptrdiff_t</i>. This modifier was introduced in C99.</dd> 
<dt><b>w</b><i>N</i></dt> 
<dd>A following integer conversion corresponds to an integer of a width of <i>N</i> bits (C23).</dd> 
<dt><b>z</b></dt> 
<dd>As for <b>h</b>, but the next pointer is a pointer to a <i>size_t</i>. This modifier was introduced in C99.</dd>
</dl>
<p>The following <i>conversion specifiers</i> are available:</p>
<dl> 
<dt><b>%</b></dt> 
<dd>Matches a literal '%'. That is, <b>%%</b> in the format string matches a single input '%' character. No conversion is done (but initial white space characters are discarded), and assignment does not occur.</dd> 
<dt><b>d</b></dt> 
<dd>Matches an optionally signed decimal integer; the next pointer must be a pointer to <i>int</i>.</dd> 
<dt><b>i</b></dt> 
<dd>Matches an optionally signed integer; the next pointer must be a pointer to <i>int</i>. The integer is read in base 16 if it begins with <i>0x</i> or <i>0X</i>, in base 8 if it begins with <i>0</i>, and in base 10 otherwise. Only characters that correspond to the base are used.</dd> 
<dt><b>o</b></dt> 
<dd>Matches an unsigned octal integer; the next pointer must be a pointer to <i>unsigned int</i>.</dd> 
<dt><b>u</b></dt> 
<dd>Matches an unsigned decimal integer; the next pointer must be a pointer to <i>unsigned int</i>.</dd> 
<dt><b>x</b></dt> 
<dd>Matches an unsigned hexadecimal integer (that may optionally begin with a prefix of <i>0x</i> or <i>0X</i>, which is discarded); the next pointer must be a pointer to <i>unsigned int</i>.</dd> 
<dt><b>X</b></dt> 
<dd>Equivalent to <b>x</b>.</dd> 
<dt><b>f</b></dt> 
<dd>Matches an optionally signed floating-point number; the next pointer must be a pointer to <i>float</i>.</dd> 
<dt><b>e</b></dt> 
<dd>Equivalent to <b>f</b>.</dd> 
<dt><b>g</b></dt> 
<dd>Equivalent to <b>f</b>.</dd> 
<dt><b>E</b></dt> 
<dd>Equivalent to <b>f</b>.</dd> 
<dt><b>a</b></dt> 
<dd>(C99) Equivalent to <b>f</b>.</dd> 
<dt><b>s</b></dt> 
<dd>Matches a sequence of non-white-space characters; the next pointer must be a pointer to the initial element of a character array that is long enough to hold the input sequence and the terminating null byte ('\0'), which is added automatically. The input string stops at white space or at the maximum field width, whichever occurs first.</dd> 
<dt><b>c</b></dt> 
<dd>Matches a sequence of characters whose length is specified by the <i>maximum field width</i> (default 1); the next pointer must be a pointer to <i>char</i>, and there must be enough room for all the characters (no terminating null byte is added). The usual skip of leading white space is suppressed. To skip white space first, use an explicit space in the format. This conversion only succeeds if the number of characters specified by the maximum field can be matched.</dd> 
<dt><b>[</b></dt> 
<dd>Matches a nonempty sequence of characters from the specified set of accepted characters; the next pointer must be a pointer to <i>char</i>, and there must be enough room for all the characters in the string, plus a terminating null byte. The usual skip of leading white space is suppressed. The string is to be made up of characters in (or not in) a particular set; the set is defined by the characters between the open bracket <b>[</b> character and a close bracket <b>]</b> character. The set <i>excludes</i> those characters if the first character after the open bracket is a circumflex (<b>^</b>). To include a close bracket in the set, make it the first character after the open bracket or the circumflex; any other position will end the set. The hyphen character <b>-</b> is also special; when placed between two other characters, it adds all intervening characters to the set. To include a hyphen, make it the last character before the final close bracket. For instance, <b>[^]0-9-]</b> means the set &quot;everything except close bracket, zero through nine, and hyphen&quot;. The string ends with the appearance of a character not in the (or, with a circumflex, in) set or when the field width runs out.</dd> 
<dt><b>p</b></dt> 
<dd>Matches a pointer value (as printed by <b>%p</b> in <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)); the next pointer must be a pointer to a pointer to <i>void</i>.</dd> 
<dt><b>n</b></dt> 
<dd>Nothing is expected; instead, the number of characters consumed thus far from the input is stored through the next pointer, which must be a pointer to <i>int</i>, or variant whose size matches the (optionally) supplied integer length modifier. This is <i>not</i> a conversion and does <i>not</i> increase the count returned by the function. The assignment can be suppressed with the <b>*</b> assignment-suppression character, but the effect on the return value is undefined. Therefore <b>%*n</b> conversions should not be used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, these functions return the number of input items successfully matched and assigned; this can be fewer than provided for, or even zero, in the event of an early matching failure.</p>
<p>The value <b>EOF</b> is returned if the end of input is reached before either the first successful conversion or a matching failure occurs.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EILSEQ</b></dt> 
<dd>Input byte sequence does not form a valid character.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Not enough arguments; or <i>format</i> is NULL.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sscanf (), vsscanf ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001.</p>
<p>The <b>q</b> specifier is the 4.4BSD notation for <i>long long</i>, while <b>ll</b> or the usage of <b>L</b> in integer conversions is the GNU notation.</p>
<p>The Linux version of these functions is based on the <i>GNU</i> <i>libio</i> library. Take a look at the <b><a href="/docs/linux/man/1-info/">info</a></b>(1) documentation of <i>GNU</i> <i>libc (glibc-1.08)</i> for a more concise description.</p> <h2>NOTES</h2> <h3>The 'a' assignment-allocation modifier</h3>
<p>Originally, the GNU C library supported dynamic allocation for string inputs (as a nonstandard extension) via the <b>a</b> character. (This feature is present at least as far back as glibc 2.0.) Thus, one could write the following to have <b>sscanf</b>() allocate a buffer for a string, with a pointer to that buffer being returned in <i>*buf</i>:</p>

<pre>char *buf;
sscanf(str, &quot;%as&quot;, &amp;buf);
</pre><p>The use of the letter <b>a</b> for this purpose was problematic, since <b>a</b> is also specified by the ISO C standard as a synonym for <b>f</b> (floating-point input). POSIX.1-2008 instead specifies the <b>m</b> modifier for assignment allocation (as documented in DESCRIPTION, above).</p>
<p>Note that the <b>a</b> modifier is not available if the program is compiled with <i>gcc -std=c99</i> or <i>gcc -D_ISOC99_SOURCE</i> (unless <b>_GNU_SOURCE</b> is also specified), in which case the <b>a</b> is interpreted as a specifier for floating-point numbers (see above).</p>
<p>Support for the <b>m</b> modifier was added to glibc 2.7, and new programs should use that modifier instead of <b>a</b>.</p>
<p>As well as being standardized by POSIX, the <b>m</b> modifier has the following further advantages over the use of <b>a</b>:</p>
<dl> 
<dt>•</dt> 
<dd>It may also be applied to <b>%c</b> conversion specifiers (e.g., <b>%3mc</b>).</dd> 
<dt>•</dt> 
<dd>It avoids ambiguity with respect to the <b>%a</b> floating-point conversion specifier (and is unaffected by <i>gcc -std=c99</i> etc.).</dd>
</dl> <h2>BUGS</h2> <h3>Numeric conversion specifiers</h3>
<p>Use of the numeric conversion specifiers produces undefined behavior for invalid input. See <a href="https://port70.net/%7Ensz/c/c11/n1570.html#7.21.6.2p10">C11 7.21.6.2/10</a>. This is a bug in the ISO C standard, and not an inherent design issue with the API. However, current implementations are not safe from that bug, so it is not recommended to use them. Instead, programs should use functions such as <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3) to parse numeric input. Alternatively, mitigate it by specifying a maximum field width.</p> <h3>Nonstandard modifiers</h3>
<p>These functions are fully C99 conformant, but provide the additional modifiers <b>q</b> and <b>a</b> as well as an additional behavior of the <b>L</b> and <b>ll</b> modifiers. The latter may be considered to be a bug, as it changes the behavior of modifiers defined in C99.</p>
<p>Some combinations of the type modifiers and conversion specifiers defined by C99 do not make sense (e.g., <b>%Ld</b>). While they may have a well-defined behavior on Linux, this need not to be so on other systems. Therefore it usually is better to use modifiers that are not defined by C99 at all, that is, use <b>q</b> instead of <b>L</b> in combination with <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, and <b>X</b> conversions or <b>ll</b>.</p>
<p>The usage of <b>q</b> is not the same as on 4.4BSD, as it may be used in float conversions equivalently to <b>L</b>.</p> <h2>EXAMPLES</h2>
<p>To use the dynamic allocation conversion specifier, specify <b>m</b> as a length modifier (thus <b>%ms</b> or <b>%m[</b><i>range</i><b>]</b>). The caller must <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the returned string, as in the following example:</p>

<pre>char *p;
int n;
errno = 0;
n = sscanf(str, &quot;%m[a-z]&quot;, &amp;p);
if (n == 1) {
    printf(&quot;read: %s\n&quot;, p);
    free(p);
} else if (errno != 0) {
    perror(&quot;sscanf&quot;);
} else {
    fprintf(stderr, &quot;No matching characters\n&quot;);
}
</pre><p>As shown in the above example, it is necessary to call <b><a href="/docs/linux/man/3-free/">free</a></b>(3) only if the <b>sscanf</b>() call successfully read a string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getc/">getc</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3), <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3), <b><a href="/docs/linux/man/3-strtoul/">strtoul</a></b>(3)</p>
