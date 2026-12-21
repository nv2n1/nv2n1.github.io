---
title: "towlower_l(3)"
name: "towlower_l"
section: "3"
letter: "t"
url: "/docs/linux/man/3-towlower_l/"
description: "towlower, towlower_l – convert a wide character to lowercase"
---

<p>towlower, towlower_l – convert a wide character to lowercase</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wctype.h&gt;
wint_t towlower(wint_t wc);
wint_t towlower_l(wint_t wc, locale_t locale);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>towlower_l():</p><pre><code>    Since glibc 2.10:
        _XOPEN_SOURCE &gt;= 700
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>towlower</b>() function is the wide-character equivalent of the <b><a href="/docs/linux/man/3-tolower/">tolower</a></b>(3) function. If <i>wc</i> is an uppercase wide character, and there exists a lowercase equivalent in the current locale, it returns the lowercase equivalent of <i>wc</i>. In all other cases, <i>wc</i> is returned unchanged.</p>
<p>The <b>towlower_l</b>() function performs the same task, but performs the conversion based on the character type information in the locale specified by <i>locale</i>. The behavior of <b>towlower_l</b>() is undefined if <i>locale</i> is the special locale object <b>LC_GLOBAL_LOCALE</b> (see <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3)) or is not a valid locale object handle.</p>
<p>The argument <i>wc</i> must be representable as a <i>wchar_t</i> and be a valid character in the locale or be the value <b>WEOF</b>.</p> <h2>RETURN VALUE</h2>
<p>If <i>wc</i> was convertible to lowercase, <b>towlower</b>() returns its lowercase equivalent; otherwise it returns <i>wc</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>towlower ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>towlower_l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>towlower</b>()</dt> 
<dd>C11, POSIX.1-2008 (XSI).</dd> 
<dt><b>towlower_l</b>()</dt> 
<dd>POSIX.1-2008.</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><b>towlower</b>()</dt> 
<dd>C99, POSIX.1-2001 (XSI). Obsolete in POSIX.1-2008 (XSI).</dd> 
<dt><b>towlower_l</b>()</dt> 
<dd>glibc 2.3. POSIX.1-2008.</dd>
</dl> <h2>NOTES</h2>
<p>The behavior of these functions depends on the <b>LC_CTYPE</b> category of the locale.</p>
<p>These functions are not very appropriate for dealing with Unicode characters, because Unicode knows about three cases: upper, lower, and title case.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iswlower/">iswlower</a></b>(3), <b><a href="/docs/linux/man/3-towctrans/">towctrans</a></b>(3), <b><a href="/docs/linux/man/3-towupper/">towupper</a></b>(3), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
