---

title: "localeconv(3)"
name: "localeconv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-localeconv/"
description: "localeconv – get numeric formatting information"
---

<p>localeconv – get numeric formatting information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale.h&gt;
struct lconv *localeconv(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>localeconv</b>() function returns a pointer to a <i>struct lconv</i> for the current locale. This structure is shown in <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7), and contains all values associated with the locale categories <b>LC_NUMERIC</b> and <b>LC_MONETARY</b>. Programs may also use the functions <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and <b><a href="/docs/linux/man/3-strfmon/">strfmon</a></b>(3), which behave according to the actual locale in use.</p> <h2>RETURN VALUE</h2>
<p>The <b>localeconv</b>() function returns a pointer to a filled in <i>struct lconv</i>. This structure may be (in glibc, <i>is</i>) statically allocated, and may be overwritten by subsequent calls. According to POSIX, the caller should not modify the contents of this structure. The <b>localeconv</b>() function always succeeds.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>localeconv ()</td> <td>Thread safety</td> <td>MT-Unsafe race:localeconv locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11.</p> <h2>HISTORY</h2>
<p>C89.</p> <h2>BUGS</h2>
<p>The <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) family of functions may or may not honor the current locale.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1), <b><a href="/docs/linux/man/3-isalpha/">isalpha</a></b>(3), <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
