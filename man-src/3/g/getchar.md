---

title: "getchar(3)"
name: "getchar"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getchar/"
description: "fgetc, getchar, ungetc – FILE get character"
---

<p>fgetc, getchar, ungetc – FILE get character</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int fgetc(FILE *stream);
int getchar(void);
int ungetc(int c, FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p><b>fgetc</b>() reads the next character from <i>stream</i> and returns it as an <i>unsigned char</i> cast to an <i>int</i>, or <b>EOF</b> on end of file or error.</p>
<p><b>getchar</b>() is equivalent to <i>fgetc(stdin)</i>.</p>
<p><b>ungetc</b>() pushes <i>c</i> back to <i>stream</i>, cast to <i>unsigned char</i>, where it is available for subsequent read operations. Pushed-back characters will be returned in reverse order; only one pushback is guaranteed.</p>
<p>Calls to the functions described here can be mixed with each other and with calls to other input functions from the <i>stdio</i> library for the same input stream.</p>
<p>For nonlocking counterparts, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>fgetc</b>() and <b>getchar</b>() return the character read as an <i>unsigned char</i> cast to an <i>int</i> or <b>EOF</b> on end of file or error.</p>
<p><b>ungetc</b>() returns <i>c</i> on success, or <b>EOF</b> on error.</p>
<p>On error, <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-read/">read</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fgetc (), getchar (), ungetc ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h2>NOTES</h2>
<p>It is not advisable to mix calls to input functions from the <i>stdio</i> library with low-level calls to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) for the file descriptor associated with the input stream; the results will be undefined and very probably not what you want.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3), <b><a href="/docs/linux/man/3-fgetwc/">fgetwc</a></b>(3), <b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3), <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3), <b><a href="/docs/linux/man/3-getline/">getline</a></b>(3), <b><a href="/docs/linux/man/3-gets/">gets</a></b>(3), <b><a href="/docs/linux/man/3-getwchar/">getwchar</a></b>(3), <b><a href="/docs/linux/man/3-puts/">puts</a></b>(3), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3), <b><a href="/docs/linux/man/3-ungetwc/">ungetwc</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p>
