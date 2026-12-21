---

title: "isxdigit_l(3)"
name: "isxdigit_l"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isxdigit_l/"
description: "isalnum, isalpha, isascii, isblank, iscntrl, isdigit, isgraph, islower, isprint, ispunct, isspace, isupper, isxdigit, isalnum_l, isalpha_l, isascii_l, isblank_l, iscntrl_l, isdigit_l, isgraph_l, islower_l, isprint_l, ispunct_l, isspace_l, isupper_l, isxdigit_l – character classification functions"
---

<p>isalnum, isalpha, isascii, isblank, iscntrl, isdigit, isgraph, islower, isprint, ispunct, isspace, isupper, isxdigit, isalnum_l, isalpha_l, isascii_l, isblank_l, iscntrl_l, isdigit_l, isgraph_l, islower_l, isprint_l, ispunct_l, isspace_l, isupper_l, isxdigit_l - character classification functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ctype.h&gt;
int isalnum(int c);
int isalpha(int c);
int iscntrl(int c);
int isdigit(int c);
int isgraph(int c);
int islower(int c);
int isprint(int c);
int ispunct(int c);
int isspace(int c);
int isupper(int c);
int isxdigit(int c);
int isascii(int c);
int isblank(int c);
int isalnum_l(int c, locale_t locale);
int isalpha_l(int c, locale_t locale);
int isblank_l(int c, locale_t locale);
int iscntrl_l(int c, locale_t locale);
int isdigit_l(int c, locale_t locale);
int isgraph_l(int c, locale_t locale);
int islower_l(int c, locale_t locale);
int isprint_l(int c, locale_t locale);
int ispunct_l(int c, locale_t locale);
int isspace_l(int c, locale_t locale);
int isupper_l(int c, locale_t locale);
int isxdigit_l(int c, locale_t locale);
int isascii_l(int c, locale_t locale);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>isascii():</p><pre><code>    _XOPEN_SOURCE
        || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _SVID_SOURCE</code></pre><p>isblank():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><p>isalnum_l(), isalpha_l(), isblank_l(), iscntrl_l(), isdigit_l(), isgraph_l(), islower_l(), isprint_l(), ispunct_l(), isspace_l(), isupper_l(), isxdigit_l():</p><pre><code>    Since glibc 2.10:
        _XOPEN_SOURCE &gt;= 700
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><p>isascii_l():</p><pre><code>    Since glibc 2.10:
        _XOPEN_SOURCE &gt;= 700 &amp;&amp; (_SVID_SOURCE || _BSD_SOURCE)
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions check whether <i>c</i>, which must have the value of an <i>unsigned char</i> or <b>EOF</b>, falls into a certain character class according to the specified locale. The functions without the &quot;_l&quot; suffix perform the check based on the current locale.</p>
<p>The functions with the &quot;_l&quot; suffix perform the check based on the locale specified by the locale object <i>locale</i>. The behavior of these functions is undefined if <i>locale</i> is the special locale object <b>LC_GLOBAL_LOCALE</b> (see <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3)) or is not a valid locale object handle.</p>
<p>The list below explains the operation of the functions without the &quot;_l&quot; suffix; the functions with the &quot;_l&quot; suffix differ only in using the locale object <i>locale</i> instead of the current locale.</p>
<dl> 
<dt><b>isalnum</b>()</dt> 
<dd>checks for an alphanumeric character; it is equivalent to <i>(isalpha(c) || isdigit(c))</i>.</dd> 
<dt><b>isalpha</b>()</dt> 
<dd>checks for an alphabetic character; in the standard <b>&quot;C&quot;</b> locale, it is equivalent to <i>(isupper(c) || islower(c))</i>. In some locales, there may be additional characters for which <b>isalpha</b>() is true—letters which are neither uppercase nor lowercase.</dd> 
<dt><b>isascii</b>()</dt> 
<dd>checks whether <i>c</i> is a 7-bit <i>unsigned char</i> value that fits into the ASCII character set.</dd> 
<dt><b>isblank</b>()</dt> 
<dd>checks for a blank character; that is, a space or a tab.</dd> 
<dt><b>iscntrl</b>()</dt> 
<dd>checks for a control character.</dd> 
<dt><b>isdigit</b>()</dt> 
<dd>checks for a digit (0 through 9).</dd> 
<dt><b>isgraph</b>()</dt> 
<dd>checks for any printable character except space.</dd> 
<dt><b>islower</b>()</dt> 
<dd>checks for a lowercase character.</dd> 
<dt><b>isprint</b>()</dt> 
<dd>checks for any printable character including space.</dd> 
<dt><b>ispunct</b>()</dt> 
<dd>checks for any printable character which is not a space or an alphanumeric character.</dd> 
<dt><b>isspace</b>()</dt> 
<dd>checks for white-space characters. In the <b>&quot;C&quot;</b> and <b>&quot;POSIX&quot;</b> locales, these are: space, form-feed (<b>'\f'</b>), newline (<b>'\n'</b>), carriage return (<b>'\r'</b>), horizontal tab (<b>'\t'</b>), and vertical tab (<b>'\v'</b>).</dd> 
<dt><b>isupper</b>()</dt> 
<dd>checks for an uppercase letter.</dd> 
<dt><b>isxdigit</b>()</dt> 
<dd>checks for hexadecimal digits, that is, one of <br/> <b>0 1 2 3 4 5 6 7 8 9 a b c d e f A B C D E F</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The values returned are nonzero if the character <i>c</i> falls into the tested class, and zero if not.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>isalnum (), isalpha (), isascii (), isblank (), iscntrl (), isdigit (), isgraph (), islower (), isprint (), ispunct (), isspace (), isupper (), isxdigit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>isalnum</b>()</dt> 
 
<dt><b>isalpha</b>()</dt> 
 
<dt><b>iscntrl</b>()</dt> 
 
<dt><b>isdigit</b>()</dt> 
 
<dt><b>isgraph</b>()</dt> 
 
<dt><b>islower</b>()</dt> 
 
<dt><b>isprint</b>()</dt> 
 
<dt><b>ispunct</b>()</dt> 
 
<dt><b>isspace</b>()</dt> 
 
<dt><b>isupper</b>()</dt> 
 
<dt><b>isxdigit</b>()</dt> 
 
<dt><b>isblank</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>isascii</b>()</dt> 
 
<dt><b>isalnum_l</b>()</dt> 
 
<dt><b>isalpha_l</b>()</dt> 
 
<dt><b>isblank_l</b>()</dt> 
 
<dt><b>iscntrl_l</b>()</dt> 
 
<dt><b>isdigit_l</b>()</dt> 
 
<dt><b>isgraph_l</b>()</dt> 
 
<dt><b>islower_l</b>()</dt> 
 
<dt><b>isprint_l</b>()</dt> 
 
<dt><b>ispunct_l</b>()</dt> 
 
<dt><b>isspace_l</b>()</dt> 
 
<dt><b>isupper_l</b>()</dt> 
 
<dt><b>isxdigit_l</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>isascii_l</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>isalnum</b>()</dt> 
 
<dt><b>isalpha</b>()</dt> 
 
<dt><b>iscntrl</b>()</dt> 
 
<dt><b>isdigit</b>()</dt> 
 
<dt><b>isgraph</b>()</dt> 
 
<dt><b>islower</b>()</dt> 
 
<dt><b>isprint</b>()</dt> 
 
<dt><b>ispunct</b>()</dt> 
 
<dt><b>isspace</b>()</dt> 
 
<dt><b>isupper</b>()</dt> 
 
<dt><b>isxdigit</b>()</dt> 
<dd>C89, POSIX.1-2001.</dd> 
<dt><b>isblank</b>()</dt> 
<dd>C99, POSIX.1-2001.</dd> 
<dt><b>isascii</b>()</dt> 
<dd>POSIX.1-2001 (XSI).</dd>
<dd>POSIX.1-2008 marks it as obsolete, noting that it cannot be used portably in a localized application.</dd></dl>
<dl> 
<dt><b>isalnum_l</b>()</dt> 
 
<dt><b>isalpha_l</b>()</dt> 
 
<dt><b>isblank_l</b>()</dt> 
 
<dt><b>iscntrl_l</b>()</dt> 
 
<dt><b>isdigit_l</b>()</dt> 
 
<dt><b>isgraph_l</b>()</dt> 
 
<dt><b>islower_l</b>()</dt> 
 
<dt><b>isprint_l</b>()</dt> 
 
<dt><b>ispunct_l</b>()</dt> 
 
<dt><b>isspace_l</b>()</dt> 
 
<dt><b>isupper_l</b>()</dt> 
 
<dt><b>isxdigit_l</b>()</dt> 
<dd>glibc 2.3. POSIX.1-2008.</dd> 
<dt><b>isascii_l</b>()</dt> 
<dd>glibc 2.3.</dd>
</dl> <h2>CAVEATS</h2>
<p>The standards require that the argument <i>c</i> for these functions is either <b>EOF</b> or a value that is representable in the type <i>unsigned char</i>; otherwise, the behavior is undefined. If the argument <i>c</i> is of type <i>char</i>, it must be cast to <i>unsigned char</i>, as in the following example:</p>

<pre>char c;
...
res = toupper((unsigned char) c);
</pre><p>This is necessary because <i>char</i> may be the equivalent of <i>signed char</i>, in which case a byte where the top bit is set would be sign extended when converting to <i>int</i>, yielding a value that is outside the range of <i>unsigned char</i>.</p>
<p>The details of what characters belong to which class depend on the locale. For example, <b>isupper</b>() will not recognize an A-umlaut (Ä) as an uppercase letter in the default <b>C</b> locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iswalnum/">iswalnum</a></b>(3), <b><a href="/docs/linux/man/3-iswalpha/">iswalpha</a></b>(3), <b><a href="/docs/linux/man/3-iswblank/">iswblank</a></b>(3), <b><a href="/docs/linux/man/3-iswcntrl/">iswcntrl</a></b>(3), <b><a href="/docs/linux/man/3-iswdigit/">iswdigit</a></b>(3), <b><a href="/docs/linux/man/3-iswgraph/">iswgraph</a></b>(3), <b><a href="/docs/linux/man/3-iswlower/">iswlower</a></b>(3), <b><a href="/docs/linux/man/3-iswprint/">iswprint</a></b>(3), <b><a href="/docs/linux/man/3-iswpunct/">iswpunct</a></b>(3), <b><a href="/docs/linux/man/3-iswspace/">iswspace</a></b>(3), <b><a href="/docs/linux/man/3-iswupper/">iswupper</a></b>(3), <b><a href="/docs/linux/man/3-iswxdigit/">iswxdigit</a></b>(3), <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-toascii/">toascii</a></b>(3), <b><a href="/docs/linux/man/3-tolower/">tolower</a></b>(3), <b><a href="/docs/linux/man/3-toupper/">toupper</a></b>(3), <b><a href="/docs/linux/man/3-uselocale/">uselocale</a></b>(3), <b><a href="/docs/linux/man/7-ascii/">ascii</a></b>(7), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
