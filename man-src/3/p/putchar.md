---
title: "putchar(3)"
name: "putchar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-putchar/"
description: "fputc, fputs, putc, putchar, puts – output of characters and strings"
---

<p>fputc, fputs, putc, putchar, puts – output of characters and strings</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
int fputc(int c, FILE *stream);
int putc(int c, FILE *stream);
int putchar(int c);
int fputs(const char *restrict s, FILE *restrict stream);
int puts(const char *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>fputc</b>() writes the character <i>c</i>, cast to an <i>unsigned char</i>, to <i>stream</i>.</p>
<p><b>putc</b>() is equivalent to <b>fputc</b>() except that it may be implemented as a macro which evaluates <i>stream</i> more than once.</p>
<p><i>putchar(c)</i> is equivalent to <i>putc(c, stdout)</i>.</p>
<p><b>fputs</b>() writes the string <i>s</i> to <i>stream</i>, without its terminating null byte ('\0').</p>
<p><b>puts</b>() writes the string <i>s</i> and a trailing newline to <i>stdout</i>.</p>
<p>Calls to the functions described here can be mixed with each other and with calls to other output functions from the <i>stdio</i> library for the same output stream.</p>
<p>For nonlocking counterparts, see <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>fputc</b>(), <b>putc</b>(), and <b>putchar</b>() return the character written as an <i>unsigned char</i> cast to an <i>int</i> or <b>EOF</b> on error.</p>
<p><b>puts</b>() and <b>fputs</b>() return a nonnegative number on success, or <b>EOF</b> on error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fputc (), fputs (), putc (), putchar (), puts ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, C99.</p> <h2>BUGS</h2>
<p>It is not advisable to mix calls to output functions from the <i>stdio</i> library with low-level calls to <b><a href="/docs/linux/man/2-write/">write</a></b>(2) for the file descriptor associated with the same output stream; the results will be undefined and very probably not what you want.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3), <b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fputwc/">fputwc</a></b>(3), <b><a href="/docs/linux/man/3-fputws/">fputws</a></b>(3), <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3), <b><a href="/docs/linux/man/3-fwrite/">fwrite</a></b>(3), <b><a href="/docs/linux/man/3-putwchar/">putwchar</a></b>(3), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
