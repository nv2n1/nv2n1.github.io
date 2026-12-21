---

title: "max(3)"
name: "max"
section: "3"
letter: "m"
url: "/docs/linux/man/3-max/"
description: "MAX, MIN – maximum or minimum of two values"
---

<p>MAX, MIN – maximum or minimum of two values</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
MAX(a, b);
MIN(a, b);</code></pre><h2>DESCRIPTION</h2>
<p>These macros return the maximum or minimum of <i>a</i> and <i>b</i>.</p> <h2>RETURN VALUE</h2>
<p>These macros return the value of one of their arguments, possibly converted to a different type (see BUGS).</p> <h2>ERRORS</h2>
<p>These macros may raise the &quot;invalid&quot; floating-point exception when any of the arguments is NaN.</p> <h2>STANDARDS</h2>
<p>GNU, BSD.</p> <h2>NOTES</h2>
<p>If either of the arguments is of a floating-point type, you might prefer to use <b><a href="/docs/linux/man/3-fmax/">fmax</a></b>(3) or <b><a href="/docs/linux/man/3-fmin/">fmin</a></b>(3), which can handle NaN.</p>
<p>The arguments may be evaluated more than once, or not at all.</p>
<p>Some UNIX systems might provide these macros in a different header, or not at all.</p> <h2>BUGS</h2>
<p>Due to the usual arithmetic conversions, the result of these macros may be very different from either of the arguments. To avoid this, ensure that both arguments have the same type.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/param.h&gt;
int
main(int argc, char *argv[])
{
    int a, b, x;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;num&gt; &lt;num&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    a = atoi(argv[1]);
    b = atoi(argv[2]);
    x = MAX(a, b);
    printf(&quot;MAX(%d, %d) is %d\n&quot;, a, b, x);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fmax/">fmax</a></b>(3), <b><a href="/docs/linux/man/3-fmin/">fmin</a></b>(3)</p>
