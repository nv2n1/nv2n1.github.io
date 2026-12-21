---

title: "vfwprintf(3)"
name: "vfwprintf"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vfwprintf/"
description: "wprintf, fwprintf, swprintf, vwprintf, vfwprintf, vswprintf – formatted wide-character output conversion"
---

<p>wprintf, fwprintf, swprintf, vwprintf, vfwprintf, vswprintf – formatted wide-character output conversion</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;wchar.h&gt;
int wprintf(const wchar_t *restrict format, ...);
int fwprintf(FILE *restrict stream,
             const wchar_t *restrict format, ...);
int swprintf(size_t n;
             wchar_t wcs[restrict n], size_t n,
             const wchar_t *restrict format, ...);
int vwprintf(const wchar_t *restrict format, va_list args);
int vfwprintf(FILE *restrict stream,
             const wchar_t *restrict format, va_list args);
int vswprintf(size_t n;
             wchar_t wcs[restrict n], size_t n,
             const wchar_t *restrict format, va_list args);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>All functions shown above:</p><pre><code>    _XOPEN_SOURCE &gt;= 500 || _ISOC99_SOURCE
        || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wprintf</b>() family of functions is the wide-character equivalent of the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) family of functions. It performs formatted output of wide characters.</p>
<p>The <b>wprintf</b>() and <b>vwprintf</b>() functions perform wide-character output to <i>stdout</i>. <i>stdout</i> must not be byte oriented; see <b><a href="/docs/linux/man/3-fwide/">fwide</a></b>(3) for more information.</p>
<p>The <b>fwprintf</b>() and <b>vfwprintf</b>() functions perform wide-character output to <i>stream</i>. <i>stream</i> must not be byte oriented; see <b><a href="/docs/linux/man/3-fwide/">fwide</a></b>(3) for more information.</p>
<p>The <b>swprintf</b>() and <b>vswprintf</b>() functions perform wide-character output to an array of wide characters. The programmer must ensure that there is room for at least <i>n</i> wide characters at <i>wcs</i>.</p>
<p>These functions are like the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-vprintf/">vprintf</a></b>(3), <b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3), <b><a href="/docs/linux/man/3-vfprintf/">vfprintf</a></b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3), <b><a href="/docs/linux/man/3-vsprintf/">vsprintf</a></b>(3) functions except for the following differences:</p>
<dl> 
<dt><b>•</b></dt> 
<dd>The <i>format</i> string is a wide-character string.</dd> 
<dt><b>•</b></dt> 
<dd>The output consists of wide characters, not bytes.</dd> 
<dt><b>•</b></dt> 
<dd><b>swprintf</b>() and <b>vswprintf</b>() take a <i>n</i> argument, <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) and <b><a href="/docs/linux/man/3-vsprintf/">vsprintf</a></b>(3) do not. (<b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3) and <b><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></b>(3) take a <i>n</i> argument, but these functions do not return -1 upon buffer overflow on Linux.)</dd>
</dl>
<p>The treatment of the conversion characters <b>c</b> and <b>s</b> is different:</p>
<dl> 
<dt><b>c</b></dt> 
<dd>If no <b>l</b> modifier is present, the <i>int</i> argument is converted to a wide character by a call to the <b><a href="/docs/linux/man/3-btowc/">btowc</a></b>(3) function, and the resulting wide character is written. If an <b>l</b> modifier is present, the <i>wint_t</i> (wide character) argument is written.</dd> 
<dt><b>s</b></dt> 
<dd>If no <b>l</b> modifier is present: the <i>const char *</i> argument is expected to be a pointer to an array of character type (pointer to a string) containing a multibyte character sequence beginning in the initial shift state. Characters from the array are converted to wide characters (each by a call to the <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3) function with a conversion state starting in the initial state before the first byte). The resulting wide characters are written up to (but not including) the terminating null wide character (L'\0'). If a precision is specified, no more wide characters than the number specified are written. Note that the precision determines the number of <i>wide characters</i> written, not the number of <i>bytes</i> or <i>screen positions</i>. The array must contain a terminating null byte ('\0'), unless a precision is given and it is so small that the number of converted wide characters reaches it before the end of the array is reached. If an <b>l</b> modifier is present: the <i>const wchar_t *</i> argument is expected to be a pointer to an array of wide characters. Wide characters from the array are written up to (but not including) a terminating null wide character. If a precision is specified, no more than the number specified are written. The array must contain a terminating null wide character, unless a precision is given and it is smaller than or equal to the number of wide characters in the array.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The functions return the number of wide characters written, excluding the terminating null wide character in case of the functions <b>swprintf</b>() and <b>vswprintf</b>(). On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-write/">write</a></b>(2) and <b><a href="/docs/linux/man/3-putwc/">putwc</a></b>(3). In addition, the following error may occur:</p>
<dl> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The value to be returned is greater than <b>INT_MAX</b>.</dd>
</dl>
<p>The <b>fwprintf</b>() and <b>wprintf</b>() functions may fail additionally if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient storage space is available.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>wprintf (), fwprintf (), swprintf (), vwprintf (), vfwprintf (), vswprintf ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>wprintf</b>() et al. depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>If the <i>format</i> string contains non-ASCII wide characters, the program will work correctly only if the <b>LC_CTYPE</b> category of the current locale at run time is the same as the <b>LC_CTYPE</b> category of the current locale at compile time. This is because the <i>wchar_t</i> representation is platform- and locale-dependent. (The glibc represents wide characters using their Unicode (ISO/IEC 10646) code point, but other platforms don't do this. Also, the use of C99 universal character names of the form \unnnn does not solve this problem.) Therefore, in internationalized programs, the <i>format</i> string should consist of ASCII wide characters only, or should be constructed at run time in an internationalized way (e.g., using <b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3) or <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), followed by <b><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></b>(3)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fprintf/">fprintf</a></b>(3), <b><a href="/docs/linux/man/3-fputwc/">fputwc</a></b>(3), <b><a href="/docs/linux/man/3-fwide/">fwide</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3)</p>
