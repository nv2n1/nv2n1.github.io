---
title: "_Generic(3)"
name: "_generic"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_generic/"
description: "_Generic – type-generic selection"
---

<p>_Generic – type-generic selection</p> <h2>SYNOPSIS</h2>
<pre><code>_Generic(expression, type1: e1, ... /*, default: e */);</code></pre><h2>DESCRIPTION</h2>
<p><b>_Generic</b>() evaluates the path of code under the type selector that is compatible with the type of the controlling <i>expression</i>, or <b>default:</b> if no type is compatible.</p>
<p><i>expression</i> is not evaluated.</p>
<p>This is especially useful for writing type-generic macros, that will behave differently depending on the type of the argument.</p> <h2>STANDARDS</h2>
<p>C11.</p> <h2>HISTORY</h2>
<p>C11.</p> <h2>EXAMPLES</h2>
<p>The following program demonstrates how to write a replacement for the standard <b><a href="/docs/linux/man/3-imaxabs/">imaxabs</a></b>(3) function, which being a function can't really provide what it promises: seamlessly upgrading to the widest available type.</p>
<dl> 
 
<dd> <pre>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#define my_imaxabs  _Generic(INTMAX_C(0),  \
    long:           labs,                  \
    long long:      llabs                  \
/*  long long long: lllabs */              \
)
int
main(void)
{
    off_t  a;
    a = -42;
    printf(&quot;imaxabs(%jd) == %jd\n&quot;, (intmax_t) a, my_imaxabs(a));
    printf(&quot;&amp;imaxabs == %p\n&quot;, &amp;my_imaxabs);
    printf(&quot;&amp;labs    == %p\n&quot;, &amp;labs);
    printf(&quot;&amp;llabs   == %p\n&quot;, &amp;llabs);
    exit(EXIT_SUCCESS);
}
    </pre> </dd>
</dl>
