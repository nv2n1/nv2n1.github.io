---
title: "muntrace(3)"
name: "muntrace"
section: "3"
letter: "m"
url: "/docs/linux/man/3-muntrace/"
description: "mtrace, muntrace – malloc tracing"
---

<p>mtrace, muntrace – malloc tracing</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mcheck.h&gt;
void mtrace(void);
void muntrace(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mtrace</b>() function installs hook functions for the memory-allocation functions (<b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3) <b><a href="/docs/linux/man/3-memalign/">memalign</a></b>(3), <b><a href="/docs/linux/man/3-free/">free</a></b>(3)). These hook functions record tracing information about memory allocation and deallocation. The tracing information can be used to discover memory leaks and attempts to free nonallocated memory in a program.</p>
<p>The <b>muntrace</b>() function disables the hook functions installed by <b>mtrace</b>(), so that tracing information is no longer recorded for the memory-allocation functions. If no hook functions were successfully installed by <b>mtrace</b>(), <b>muntrace</b>() does nothing.</p>
<p>When <b>mtrace</b>() is called, it checks the value of the environment variable <b>MALLOC_TRACE</b>, which should contain the pathname of a file in which the tracing information is to be recorded. If the pathname is successfully opened, it is truncated to zero length.</p>
<p>If <b>MALLOC_TRACE</b> is not set, or the pathname it specifies is invalid or not writable, then no hook functions are installed, and <b>mtrace</b>() has no effect. In set-user-ID and set-group-ID programs, <b>MALLOC_TRACE</b> is ignored, and <b>mtrace</b>() has no effect.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mtrace (), muntrace ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>NOTES</h2>
<p>In normal usage, <b>mtrace</b>() is called once at the start of execution of a program, and <b>muntrace</b>() is never called.</p>
<p>The tracing output produced after a call to <b>mtrace</b>() is textual, but not designed to be human readable. The GNU C library provides a Perl script, <b><a href="/docs/linux/man/1-mtrace/">mtrace</a></b>(1), that interprets the trace log and produces human-readable output. For best results, the traced program should be compiled with debugging enabled, so that line-number information is recorded in the executable.</p>
<p>The tracing performed by <b>mtrace</b>() incurs a performance penalty (if <b>MALLOC_TRACE</b> points to a valid, writable pathname).</p> <h2>BUGS</h2>
<p>The line-number information produced by <b><a href="/docs/linux/man/1-mtrace/">mtrace</a></b>(1) is not always precise: the line number references may refer to the previous or following (nonblank) line of the source code.</p> <h2>EXAMPLES</h2>
<p>The shell session below demonstrates the use of the <b>mtrace</b>() function and the <b><a href="/docs/linux/man/1-mtrace/">mtrace</a></b>(1) command in a program that has memory leaks at two different locations. The demonstration uses the following program:</p>
<p> <br/> $ <b>cat t_mtrace.c</b></p>
<pre>#include &lt;mcheck.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    mtrace();
    for (unsigned int j = 0; j &lt; 2; j++)
        malloc(100);            /* Never freed--a memory leak */
    calloc(16, 16);             /* Never freed--a memory leak */
    exit(EXIT_SUCCESS);
}
</pre><p>When we run the program as follows, we see that <b>mtrace</b>() diagnosed memory leaks at two different locations in the program:</p>

<pre>$ <b>cc -g t_mtrace.c -o t_mtrace</b>
$ <b>export MALLOC_TRACE=/tmp/t</b>
$ <b>./t_mtrace</b>
$ <b>mtrace ./t_mtrace $MALLOC_TRACE</b>
Memory not freed:
-----------------
   Address     Size     Caller
0x084c9378     0x64  at /home/cecilia/t_mtrace.c:12
0x084c93e0     0x64  at /home/cecilia/t_mtrace.c:12
0x084c9448    0x100  at /home/cecilia/t_mtrace.c:16
</pre><p>The first two messages about unfreed memory correspond to the two <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) calls inside the <i>for</i> loop. The final message corresponds to the call to <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3) (which in turn calls <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mtrace/">mtrace</a></b>(1), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-malloc_hook/">malloc_hook</a></b>(3), <b><a href="/docs/linux/man/3-mcheck/">mcheck</a></b>(3)</p>
