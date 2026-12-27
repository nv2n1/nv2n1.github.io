---
title: "curl_mvsnprintf(3)"
name: "curl_mvsnprintf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_mvsnprintf/"
description: "curl_maprintf, curl_mfprintf, curl_mprintf, curl_msnprintf, curl_msprintf, curl_mvaprintf, curl_mvfprintf, curl_mvprintf, curl_mvsnprintf, curl_mvsprintf – formatted output conversion"
---

<p>curl_maprintf, curl_mfprintf, curl_mprintf, curl_msnprintf, curl_msprintf, curl_mvaprintf, curl_mvfprintf, curl_mvprintf, curl_mvsnprintf, curl_mvsprintf – formatted output conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/mprintf.h&gt;
int curl_mprintf(const char *format, ...);
int curl_mfprintf(FILE *fd, const char *format, ...);
int curl_msprintf(char *buffer, const char *format, ...);
int curl_msnprintf(char *buffer, size_t maxlength, const char *format, ...);
int curl_mvprintf(const char *format, va_list args);
int curl_mvfprintf(FILE *fd, const char *format, va_list args);
int curl_mvsprintf(char *buffer, const char *format, va_list args);
int curl_mvsnprintf(char *buffer, size_t maxlength, const char *format,
                    va_list args);
char *curl_maprintf(const char *format , ...);
char *curl_mvaprintf(const char *format, va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>These functions produce output according to the format string and given arguments. They are mostly clones of the well-known C-style functions but there are slight differences in behavior.</p>
<p>We discourage users from using any of these functions in new applications.</p>
<p>Functions in the curl_mprintf() family produce output according to a format as described below. The functions <b>curl_mprintf()</b> and <b>curl_mvprintf()</b> write output to stdout, the standard output stream; <b>curl_mfprintf()</b> and <b>curl_mvfprintf()</b> write output to the given output stream; <b>curl_msprintf()</b>, <b>curl_msnprintf()</b>, <b>curl_mvsprintf()</b>, and <b>curl_mvsnprintf()</b> write to the character string <b>buffer</b>.</p>
<p>The functions <b>curl_msnprintf()</b> and <b>curl_mvsnprintf()</b> write at most <i>maxlength</i> bytes (including the terminating null byte ('0')) to <i>buffer</i>.</p>
<p>The functions <b>curl_mvprintf()</b>, <b>curl_mvfprintf()</b>, <b>curl_mvsprintf()</b>, <b>curl_mvsnprintf()</b> are equivalent to the functions <b>curl_mprintf()</b>, <b>curl_mfprintf()</b>, <b>curl_msprintf()</b>, <b>curl_msnprintf()</b>, respectively, except that they are called with a <i>va_list</i> instead of a variable number of arguments. These functions do not call the <i>va_end</i> macro. Because they invoke the <i>va_arg</i> macro, the value of <i>ap</i> is undefined after the call.</p>
<p>The functions <b>curl_maprintf()</b> and <b>curl_mvaprintf()</b> return the output string as pointer to a newly allocated memory area. The returned string may not be overwritten and must be <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i>ed by the receiver.</p>
<p>All of these functions write the output under the control of a format string that specifies how subsequent arguments are converted for output.</p> <h2>FORMAT STRING</h2>
<p>The format string is composed of zero or more directives: ordinary characters (not %), which are copied unchanged to the output stream; and conversion specifications, each of which results in fetching zero or more subsequent arguments. Each conversion specification is introduced by the character %, and ends with a conversion specifier. In between there may be (in this order) zero or more <i>flags</i>, an optional minimum <i>field width</i>, an optional <i>precision</i> and an optional <i>length modifier</i>.</p> <h2>The $ modifier</h2>
<p>The arguments must correspond properly with the conversion specifier. By default, the arguments are used in the order given, where each '*' (see Field width and Precision below) and each conversion specifier asks for the next argument (and it is an error if insufficiently many arguments are given). One can also specify explicitly which argument is taken, at each place where an argument is required, by writing &quot;%m$&quot; instead of '%' and &quot;*m$&quot; instead of '*', where the decimal integer m denotes the position in the argument list of the desired argument, indexed starting from 1. Thus,</p>
<pre>    curl_mprintf(&quot;%*d&quot;, width, num);</pre>
<p>and</p>
<pre>    curl_mprintf(&quot;%2$*1$d&quot;, width, num);</pre>
<p>are equivalent. The second style allows repeated references to the same argument.</p>
<p>If the style using '$' is used, it must be used throughout for all conversions taking an argument and all width and precision arguments, but it may be mixed with &quot;%%&quot; formats, which do not consume an argument. There may be no gaps in the numbers of arguments specified using '$'; for example, if arguments 1 and 3 are specified, argument 2 must also be specified somewhere in the format string.</p> <h2>Flag characters</h2>
<p>The character % is followed by zero or more of the following flags:</p>
<dl> 
<dt>#</dt> 
<dd>The value should be converted to its &quot;alternate form&quot;.</dd> 
<dt>0</dt> 
<dd>The value should be zero padded.</dd> 
<dt>-</dt> 
<dd>The converted value is to be left adjusted on the field boundary. (The default is right justification.) The converted value is padded on the right with blanks, rather than on the left with blanks or zeros. A '-' overrides a &amp;'0' if both are given.</dd> 
<dt>(space)</dt> 
<dd>(a space: ' ') A blank should be left before a positive number (or empty string) produced by a signed conversion.</dd> 
<dt>+</dt> 
<dd>A sign (+ or -) should always be placed before a number produced by a signed conversion. By default, a sign is used only for negative numbers. A '+' overrides a space if both are used.</dd>
</dl> <h2>Field width</h2>
<p>An optional decimal digit string (with nonzero first digit) specifying a minimum field width. If the converted value has fewer characters than the field width, it gets padded with spaces on the left (or right, if the left-adjustment flag has been given). Instead of a decimal digit string one may write &quot;<i>&quot; or &quot;</i>m$&quot; (for some decimal integer m) to specify that the field width is given in the next argument, or in the <i>m-th</i> argument, respectively, which must be of type int. A negative field width is taken as a '-' flag followed by a positive field width. In no case does a nonexistent or small field width cause truncation of a field; if the result of a conversion is wider than the field width, the field is expanded to contain the conversion result.</p> <h2>Precision</h2>
<p>An optional precision in the form of a period ('.') followed by an optional decimal digit string. Instead of a decimal digit string one may write &quot;*&quot; or &quot;*m$&quot; (for some decimal integer m) to specify that the precision is given in the next argument, or in the <i>m-th</i> argument, respectively, which must be of type int. If the precision is given as a single '.', the precision is taken to be zero. A negative precision is taken as if the precision were omitted. This gives the minimum number of digits to appear for <b>d</b>, <b>i</b>, <b>o</b>, <b>u</b>, <b>x</b>, and <b>X</b> conversions, the number of digits to appear after the radix character for <b>a</b>, <b>A</b>, <b>e</b>, <b>E</b>, <b>f</b>, and <b>F</b> conversions, the maximum number of significant digits for <b>g</b> and <b>G</b> conversions, or the maximum number of characters to be printed from a string for <b>s</b> and <b>S</b> conversions.</p> <h2>Length modifier</h2>
<dl> 
<dt>h</dt> 
<dd>A following integer conversion corresponds to a <i>short</i> or <i>unsigned short</i> argument.</dd> 
<dt>l</dt> 
<dd>(ell) A following integer conversion corresponds to a <i>long</i> or <i>unsigned long</i> argument, or a following n conversion corresponds to a pointer to a long argument</dd> 
<dt>ll</dt> 
<dd>(ell-ell). A following integer conversion corresponds to a <i>long long</i> or <i>unsigned long long</i> argument, or a following n conversion corresponds to a pointer to a <i>long long</i> argument.</dd> 
<dt>q</dt> 
<dd>A synonym for <b>ll</b>.</dd> 
<dt>L</dt> 
<dd>A following a, A, e, E, f, F, g, or G conversion corresponds to a long double argument.</dd> 
<dt>z</dt> 
<dd>A following integer conversion corresponds to a <i>size_t</i> or <i>ssize_t</i> argument.</dd>
</dl> <h2>Conversion specifiers</h2>
<p>A character that specifies the type of conversion to be applied. The conversion specifiers and their meanings are:</p>
<dl> 
<dt>d, i</dt> 
<dd>The int argument is converted to signed decimal notation. The precision, if any, gives the minimum number of digits that must appear; if the converted value requires fewer digits, it is padded on the left with zeros. The default precision is 1. When 0 is printed with an explicit precision 0, the output is empty.</dd> 
<dt>o, u, x, X</dt> 
<dd>The unsigned int argument is converted to unsigned octal (o), unsigned decimal (u), or unsigned hexadecimal (<b>x</b> and <b>X</b>) notation. The letters <i>abcdef</i> are used for <b>x</b> conversions; the letters <i>ABCDEF</i> are used for <b>X</b> conversions. The precision, if any, gives the minimum number of digits that must appear; if the converted value requires fewer digits, it is padded on the left with zeros. The default precision is 1. When 0 is printed with an explicit precision 0, the output is empty.</dd> 
<dt>e, E</dt> 
<dd>The double argument is rounded and output in the style <b>&quot;[-]d.ddde{+|-}dd&quot;</b></dd> 
<dt>f, F</dt> 
<dd>The double argument is rounded and output to decimal notation in the style <b>&quot;[-]ddd.ddd&quot;</b>.</dd> 
<dt>g, G</dt> 
<dd>The double argument is converted in style f or e.</dd> 
<dt>c</dt> 
<dd>The int argument is converted to an unsigned char, and the resulting character is written.</dd> 
<dt>s</dt> 
<dd>The <i>const char </i>* argument is expected to be a pointer to an array of character type (pointer to a string). Characters from the array are written up to (but not including) a terminating null byte. If a precision is specified, no more than the number specified are written. If a precision is given, no null byte need be present; if the precision is not specified, or is greater than the size of the array, the array must contain a terminating null byte.</dd> 
<dt>p</dt> 
<dd>The <i>void </i>* pointer argument is printed in hexadecimal.</dd> 
<dt>n</dt> 
<dd>The number of characters written so far is stored into the integer pointed to by the corresponding argument.</dd> 
<dt>%</dt> 
<dd>A '%' symbol is written. No argument is converted.</dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>const char *name = &quot;John&quot;;
int main(void)
{
  curl_mprintf(&quot;My name is %s\n&quot;, name);
  curl_mprintf(&quot;Pi is almost %f\n&quot;, (double)25.0 / 8);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>The <b>curl_maprintf</b> and <b>curl_mvaprintf</b> functions return a pointer to a newly allocated string, or NULL if it failed.</p>
<p>All other functions return the number of characters actually printed (excluding the null byte used to end output to strings). Note that this sometimes differ from how the POSIX versions of these functions work.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3), <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3)</p>
