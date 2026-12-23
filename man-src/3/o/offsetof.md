---
title: "offsetof(3)"
name: "offsetof"
section: "3"
letter: "o"
url: "/docs/linux/man/3-offsetof/"
description: "offsetof – offset of a structure member"
---

<p>offsetof – offset of a structure member</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
size_t offsetof(type, member);</code></pre><h2>DESCRIPTION</h2>
<p>The macro <b>offsetof</b>() returns the offset of the field <i>member</i> from the start of the structure <i>type</i>.</p>
<p>This macro is useful because the sizes of the fields that compose a structure can vary across implementations, and compilers may insert different numbers of padding bytes between fields. Consequently, an element's offset is not necessarily given by the sum of the sizes of the previous elements.</p>
<p>A compiler error will result if <i>member</i> is not aligned to a byte boundary (i.e., it is a bit field).</p> <h2>RETURN VALUE</h2>
<p><b>offsetof</b>() returns the offset of the given <i>member</i> within the given <i>type</i>, in units of bytes.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h2>EXAMPLES</h2>
<p>On a Linux/i386 system, when compiled using the default <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) options, the program below produces the following output:</p>

<pre>$<b> ./a.out</b>
offsets: i=0; c=4; d=8 a=16
sizeof(struct s)=16
</pre><h3>Program source</h3>

<pre>#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    struct s {
        int i;
        char c;
        double d;
        char a[];
    };
    /* Output is compiler dependent */
    printf(&quot;offsets: i=%zu; c=%zu; d=%zu a=%zu\n&quot;,
           offsetof(struct s, i), offsetof(struct s, c),
           offsetof(struct s, d), offsetof(struct s, a));
    printf(&quot;sizeof(struct s)=%zu\n&quot;, sizeof(struct s));
    exit(EXIT_SUCCESS);
}
</pre>
