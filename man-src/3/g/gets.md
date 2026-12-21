---

title: "gets(3)"
name: "gets"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gets/"
description: "gets – get a string from standard input (DEPRECATED)"
---

<p>gets – get a string from standard input (DEPRECATED)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
[[deprecated]] char *gets(char *s);</code></pre><h2>DESCRIPTION</h2>
<p><i>Never use this function</i>.</p>
<p><b>gets</b>() reads a line from <i>stdin</i> into the buffer pointed to by <i>s</i> until either a terminating newline or <b>EOF</b>, which it replaces with a null byte ('\0'). No check for buffer overrun is performed (see BUGS below).</p> <h2>RETURN VALUE</h2>
<p><b>gets</b>() returns <i>s</i> on success, and NULL on error or when end of file occurs while no characters have been read. However, given the lack of buffer overrun checking, there can be no guarantees that the function will even return.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gets ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001.</p>
<p>LSB deprecates <b>gets</b>(). POSIX.1-2008 marks <b>gets</b>() obsolescent. ISO C11 removes the specification of <b>gets</b>() from the C language, and since glibc 2.16, glibc header files don't expose the function declaration if the <b>_ISOC11_SOURCE</b> feature test macro is defined.</p> <h2>BUGS</h2>
<p>Never use <b>gets</b>(). Because it is impossible to tell without knowing the data in advance how many characters <b>gets</b>() will read, and because <b>gets</b>() will continue to store characters past the end of the buffer, it is extremely dangerous to use. It has been used to break computer security. Use <b>fgets</b>() instead.</p>
<p>For more information, see CWE-242 (aka &quot;Use of Inherently Dangerous Function&quot;) at http://cwe.mitre.org/data/definitions/242.html</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-ferror/">ferror</a></b>(3), <b><a href="/docs/linux/man/3-fgetc/">fgetc</a></b>(3), <b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3), <b><a href="/docs/linux/man/3-fgetwc/">fgetwc</a></b>(3), <b><a href="/docs/linux/man/3-fgetws/">fgetws</a></b>(3), <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3), <b><a href="/docs/linux/man/3-fread/">fread</a></b>(3), <b><a href="/docs/linux/man/3-fseek/">fseek</a></b>(3), <b><a href="/docs/linux/man/3-getline/">getline</a></b>(3), <b><a href="/docs/linux/man/3-getwchar/">getwchar</a></b>(3), <b><a href="/docs/linux/man/3-puts/">puts</a></b>(3), <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3), <b><a href="/docs/linux/man/3-ungetwc/">ungetwc</a></b>(3), <b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3), <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)</p>
