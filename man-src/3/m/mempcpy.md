---

title: "mempcpy(3)"
name: "mempcpy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mempcpy/"
description: "mempcpy – memory return-offset-pointer copy"
---

<p>mempcpy – memory return-offset-pointer copy</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;string.h&gt;  // see memory.h(3head)
void *mempcpy(size_t n;
              void dest[restrict n], const void src[restrict n],
              size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>This function is similar to <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), but it returns a pointer to one past the last written byte.</p>
<p>It is equivalent to</p>

<pre>memcpy(dest, src, n) + n
</pre><h2>RETURN VALUE</h2>
<p><i>dest</i> + <i>n</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mempcpy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>EXAMPLES</h2>
<pre>void *
combine(void *o1, size_t s1, void *o2, size_t s2)
{
    void *result = malloc(s1 + s2);
    if (result != NULL)
        mempcpy(mempcpy(result, o1, s1), o2, s2);
    return result;
}
</pre> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-memccpy/">memccpy</a></b>(3), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-wmempcpy/">wmempcpy</a></b>(3)</p>
