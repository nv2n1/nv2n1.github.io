---

title: "assert_perror(3)"
name: "assert_perror"
section: "3"
letter: "a"
url: "/docs/linux/man/3-assert_perror/"
description: "assert_perror – test errnum and abort"
---

<p>assert_perror – test errnum and abort</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;assert.h&gt;
void assert_perror(int errnum);</code></pre><h2>DESCRIPTION</h2>
<p>If the macro <b>NDEBUG</b> was defined at the moment <i>&lt;assert.h&gt;</i> was last included, the macro <b>assert_perror</b>() generates no code, and hence does nothing at all. Otherwise, the macro <b>assert_perror</b>() prints an error message to standard error and terminates the program by calling <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3) if <i>errnum</i> is nonzero. The message contains the filename, function name and line number of the macro call, and the output of <i>strerror(errnum)</i>.</p> <h2>RETURN VALUE</h2>
<p>No value is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>assert_perror ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>BUGS</h2>
<p>The purpose of the assert macros is to help programmers find bugs in their programs, things that cannot happen unless there was a coding mistake. However, with system or library calls the situation is rather different, and error returns can happen, and will happen, and should be tested for. Not by an assert, where the test goes away when <b>NDEBUG</b> is defined, but by proper error handling code. Never use this macro.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-abort/">abort</a></b>(3), <b><a href="/docs/linux/man/3-assert/">assert</a></b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3)</p>
