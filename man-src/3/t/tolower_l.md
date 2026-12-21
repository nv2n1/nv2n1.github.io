---
title: "tolower_l(3)"
name: "tolower_l"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tolower_l/"
description: "toupper, tolower, toupper_l, tolower_l – convert uppercase or lowercase"
---

<p>toupper, tolower, toupper_l, tolower_l – convert uppercase or lowercase</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ctype.h&gt;
int toupper(int c);
int tolower(int c);
int toupper_l(int c, locale_t locale);
int tolower_l(int c, locale_t locale);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>toupper_l(), tolower_l():</p><pre><code>    Since glibc 2.10:
        _XOPEN_SOURCE &gt;= 700
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions convert lowercase letters to uppercase, and vice versa.</p>
<p>If <i>c</i> is a lowercase letter, <b>toupper</b>() returns its uppercase equivalent, if an uppercase representation exists in the current locale. Otherwise, it returns <i>c</i>. The <b>toupper_l</b>() function performs the same task, but uses the locale referred to by the locale handle <i>locale</i>.</p>
<p>If <i>c</i> is an uppercase letter, <b>tolower</b>() returns its lowercase equivalent, if a lowercase representation exists in the current locale. Otherwise, it returns <i>c</i>. The <b>tolower_l</b>() function performs the same task, but uses the locale referred to by the locale handle <i>locale</i>.</p>
<p>If <i>c</i> is neither an <i>unsigned char</i> value nor <b>EOF</b>, the behavior of these functions is undefined.</p>
<p>The behavior of <b>toupper_l</b>() and <b>tolower_l</b>() is undefined if <i>locale</i> is the special locale object <b>LC_GLOBAL_LOCALE</b> (see <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3)) or is not a valid locale object handle.</p> <h2>RETURN VALUE</h2>
<p>The value returned is that of the converted letter, or <i>c</i> if the conversion was not possible.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>toupper (), tolower (), toupper_l (), tolower_l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>toupper</b>()</dt> 
 
<dt><b>tolower</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>toupper_l</b>()</dt> 
 
<dt><b>tolower_l</b>()</dt> 
<dd>POSIX.1-2008.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>toupper</b>()</dt> 
 
<dt><b>tolower</b>()</dt> 
<dd>C89, 4.3BSD, POSIX.1-2001.</dd> 
<dt><b>toupper_l</b>()</dt> 
 
<dt><b>tolower_l</b>()</dt> 
<dd>POSIX.1-2008.</dd>
</dl> <h2>NOTES</h2>
<p>The standards require that the argument <i>c</i> for these functions is either <b>EOF</b> or a value that is representable in the type <i>unsigned char</i>. If the argument <i>c</i> is of type <i>char</i>, it must be cast to <i>unsigned char</i>, as in the following example:</p>

<pre>char c;
...
res = toupper((unsigned char) c);
</pre><p>This is necessary because <i>char</i> may be the equivalent <i>signed char</i>, in which case a byte where the top bit is set would be sign extended when converting to <i>int</i>, yielding a value that is outside the range of <i>unsigned char</i>.</p>
<p>The details of what constitutes an uppercase or lowercase letter depend on the locale. For example, the default <b>&quot;C&quot;</b> locale does not know about umlauts, so no conversion is done for them.</p>
<p>In some non-English locales, there are lowercase letters with no corresponding uppercase equivalent; the German sharp s is one example.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-isalpha/">isalpha</a></b>(3), <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-towlower/">towlower</a></b>(3), <b><a href="/docs/linux/man/3-towupper/">towupper</a></b>(3), <b><a href="/docs/linux/man/3-uselocale/">uselocale</a></b>(3), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
