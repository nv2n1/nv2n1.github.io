---

title: "btowc(3)"
name: "btowc"
section: "3"
letter: "b"
url: "/docs/linux/man/3-btowc/"
description: "btowc – convert single byte to wide character"
---

<p>btowc – convert single byte to wide character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
wint_t btowc(int c);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>btowc</b>() function converts <i>c</i>, interpreted as a multibyte sequence of length 1, starting in the initial shift state, to a wide character and returns it. If <i>c</i> is <b>EOF</b> or not a valid multibyte sequence of length 1, the <b>btowc</b>() function returns <b>WEOF</b>.</p> <h2>RETURN VALUE</h2>
<p>The <b>btowc</b>() function returns the wide character converted from the single byte <i>c</i>. If <i>c</i> is <b>EOF</b> or not a valid multibyte sequence of length 1, it returns <b>WEOF</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>btowc ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C99, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The behavior of <b>btowc</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p>
<p>This function should never be used. It does not work for encodings which have state, and unnecessarily treats single bytes differently from multibyte sequences. Use either <b><a href="/docs/linux/man/3-mbtowc/">mbtowc</a></b>(3) or the thread-safe <b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mbrtowc/">mbrtowc</a></b>(3), <b><a href="/docs/linux/man/3-mbtowc/">mbtowc</a></b>(3), <b><a href="/docs/linux/man/3-wctob/">wctob</a></b>(3)</p>
