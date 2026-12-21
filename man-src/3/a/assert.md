---

title: "assert(3)"
name: "assert"
section: "3"
letter: "a"
url: "/docs/linux/man/3-assert/"
description: "assert – abort the program if assertion is false"
---

<p>assert – abort the program if assertion is false</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;
void assert(bool expression);</code></pre><h2>DESCRIPTION</h2>
<p>This macro can help programmers find bugs in their programs, or handle exceptional cases via a crash that will produce limited debugging output.</p>
<p>If <i>expression</i> is false (i.e., compares equal to zero), <b>assert</b>() prints an error message to standard error and terminates the program by calling <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3). The error message includes the name of the file and function containing the <b>assert</b>() call, the source code line number of the call, and the text of the argument; something like:</p>

<pre>prog: some_file.c:16: some_func: Assertion `val == 0' failed.
</pre><p>If the macro <b>NDEBUG</b> is defined at the moment <i>&lt;assert.h&gt;</i> was last included, the macro <b>assert</b>() generates no code, and hence does nothing at all. It is not recommended to define <b>NDEBUG</b> if using <b>assert</b>() to detect error conditions since the software may behave non-deterministically.</p> <h2>RETURN VALUE</h2>
<p>No value is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>assert ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, C99, POSIX.1-2001.</p>
<p>In C89, <i>expression</i> is required to be of type <i>int</i> and undefined behavior results if it is not, but in C99 it may have any scalar type.</p> <h2>BUGS</h2>
<p><b>assert</b>() is implemented as a macro; if the expression tested has side-effects, program behavior will be different depending on whether <b>NDEBUG</b> is defined. This may create Heisenbugs which go away when debugging is turned on.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-abort/">abort</a></b>(3), <b><a href="/docs/linux/man/3-assert_perror/">assert_perror</a></b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3)</p>
