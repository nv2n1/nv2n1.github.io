---

title: "fgets(3)"
name: "fgets"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fgets/"
description: "fgets – FILE get line-string"
---

<p>fgets – FILE get line-string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
char *fgets(int size;
            char s[restrict size], int size, FILE *restrict stream);</code></pre><h2>DESCRIPTION</h2>
<p><b>fgets</b>() reads in at most one less than <i>size</i> characters from <i>stream</i> and stores them into the buffer pointed to by <i>s</i>. Reading stops after an <b>EOF</b> or a newline. If a newline is read, it is stored into the buffer. A terminating null byte ('\0') is stored after the last character in the buffer.</p> <h2>RETURN VALUE</h2>
<p><b>fgets</b>() returns <i>s</i> on success.</p>
<p>When end of file occurs while no characters have been read, NULL is returned.</p>
<p>On error, NULL is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fgets ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3), <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3), <b><a href="/docs/linux/man/3-fgetws/">fgetws</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3), <b><a href="/docs/linux/man/3-getline/">getline</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
