---

title: "atexit(3)"
name: "atexit"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atexit/"
description: "atexit – register a function to be called at normal process termination"
---

<p>atexit – register a function to be called at normal process termination</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int atexit(typeof(void (void)) *function);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>atexit</b>() function registers the given <i>function</i> to be called at normal process termination, either via <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) or via return from the program's <i>main</i>(). Functions so registered are called in the reverse order of their registration; no arguments are passed.</p>
<p>The same function may be registered multiple times: it is called once for each registration.</p>
<p>POSIX.1 requires that an implementation allow at least <b>ATEXIT_MAX</b> (32) such functions to be registered. The actual limit supported by an implementation can be obtained using <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3).</p>
<p>When a child process is created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), it inherits copies of its parent's registrations. Upon a successful call to one of the <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) functions, all registrations are removed.</p> <h2>RETURN VALUE</h2>
<p>The <b>atexit</b>() function returns the value 0 if successful; otherwise, it returns a nonzero value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>atexit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>POSIX.1 says that the result of calling <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) more than once (i.e., calling <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) within a function registered using <b>atexit</b>()) is undefined. On some systems (but not Linux), this can result in an infinite recursion; portable programs should not invoke <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) inside a function registered using <b>atexit</b>().</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, C99, SVr4, 4.3BSD.</p> <h2>NOTES</h2>
<p>Functions registered using <b>atexit</b>() (and <b>on_exit</b>(3)) are not called if a process terminates abnormally because of the delivery of a signal.</p>
<p>If one of the registered functions calls <b>_exit</b>(3), then any remaining functions are not invoked, and the other process termination steps performed by <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) are not performed.</p>
<p>The <b>atexit</b>() and <b>on_exit</b>(3) functions register functions on the same list: at normal process termination, the registered functions are invoked in reverse order of their registration by these two functions.</p>
<p>According to POSIX.1, the result is undefined if <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) is used to terminate execution of one of the functions registered using <b>atexit</b>().</p> <h3>Linux notes</h3>
<p>Since glibc 2.2.3, <b>atexit</b>() (and <b>on_exit</b>(3)) can be used within a shared library to establish functions that are called when the shared library is unloaded.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
static void
bye(void)
{
    printf(&quot;That was all, folks\n&quot;);
}
int
main(void)
{
    long a;
    int i;
    a = sysconf(_SC_ATEXIT_MAX);
    printf(&quot;ATEXIT_MAX = %ld\n&quot;, a);
    i = atexit(bye);
    if (i != 0) {
        fprintf(stderr, &quot;cannot set exit function\n&quot;);
        exit(EXIT_FAILURE);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b>_exit</b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b>on_exit</b>(3)</p>
