---

title: "error_print_progname(3)"
name: "error_print_progname"
section: "3"
letter: "e"
url: "/docs/linux/man/3-error_print_progname/"
description: "error, error_at_line, error_message_count, error_one_per_line, error_print_progname – glibc error reporting functions"
---

<p>error, error_at_line, error_message_count, error_one_per_line, error_print_progname – glibc error reporting functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;error.h&gt;
void error(int status, int errnum, const char *format, ...);
void error_at_line(int status, int errnum, const char *file,
                   unsigned int line, const char *format, ...);
extern unsigned int error_message_count;
extern int error_one_per_line;
extern typeof(void (void))  *error_print_progname;</code></pre><h2>DESCRIPTION</h2>
<p><b>error</b>() is a general error-reporting function. It flushes <i>stdout</i>, and then outputs to <i>stderr</i> the program name, a colon and a space, the message specified by the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-style format string <i>format</i>, and, if <i>errnum</i> is nonzero, a second colon and a space followed by the string given by <i>strerror(errnum)</i>. Any arguments required for <i>format</i> should follow <i>format</i> in the argument list. The output is terminated by a newline character.</p>
<p>The program name printed by <b>error</b>() is the value of the global variable <b><a href="/docs/linux/man/3-program_invocation_name/">program_invocation_name</a></b>(3). <i>program_invocation_name</i> initially has the same value as <i>main</i>()'s <i>argv[0]</i>. The value of this variable can be modified to change the output of <b>error</b>().</p>
<p>If <i>status</i> has a nonzero value, then <b>error</b>() calls <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) to terminate the program using the given value as the exit status; otherwise it returns after printing the error message.</p>
<p>The <b>error_at_line</b>() function is exactly the same as <b>error</b>(), except for the addition of the arguments <i>file</i> and <i>line</i>. The output produced is as for <b>error</b>(), except that after the program name are written: a colon, the value of <i>file</i>, a colon, and the value of <i>line</i>. The preprocessor values <b>__LINE__</b> and <b>__FILE__</b> may be useful when calling <b>error_at_line</b>(), but other values can also be used. For example, these arguments could refer to a location in an input file.</p>
<p>If the global variable <i>error_one_per_line</i> is set nonzero, a sequence of <b>error_at_line</b>() calls with the same value of <i>file</i> and <i>line</i> will result in only one message (the first) being output.</p>
<p>The global variable <i>error_message_count</i> counts the number of messages that have been output by <b>error</b>() and <b>error_at_line</b>().</p>
<p>If the global variable <i>error_print_progname</i> is assigned the address of a function (i.e., is not NULL), then that function is called instead of prefixing the message with the program name and colon. The function should print a suitable string to <i>stderr</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>error ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>error_at_line ()</td> <td>Thread safety</td> <td>MT-Unsafe race: error_at_line/error_one_per_line locale</td> </tr>
</table>
<p>The internal <i>error_one_per_line</i> variable is accessed (without any form of synchronization, but since it's an <i>int</i> used once, it should be safe enough), and if <i>error_one_per_line</i> is set nonzero, the internal static variables (not exposed to users) used to hold the last printed filename and line number are accessed and modified without synchronization; the update is not atomic and it occurs before disabling cancelation, so it can be interrupted only after one of the two variables is modified. After that, <b>error_at_line</b>() is very much like <b>error</b>().</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-err/">err</a></b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3), <b><a href="/docs/linux/man/3-program_invocation_name/">program_invocation_name</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3)</p>
