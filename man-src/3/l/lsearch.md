---

title: "lsearch(3)"
name: "lsearch"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lsearch/"
description: "lfind, lsearch – linear search of an array"
---

<p>lfind, lsearch – linear search of an array</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;search.h&gt;
void *lfind(size_t *n, size_t size;
            const void key[size],
            const void base[*n * size],
            size_t *n, size_t size,
            typeof(int (const void [size], const void [size]))
                *compar);
void *lsearch(size_t *n, size_t size;
            const void key[size],
            void base[*n * size],
            size_t *n, size_t size,
            typeof(int (const void [size], const void [size]))
                *compar);</code></pre><h2>DESCRIPTION</h2>
<p><b>lfind</b>() and <b>lsearch</b>() perform a linear search for <i>key</i> in the array <i>base</i> which has <i>*n</i> elements of <i>size</i> bytes each. The comparison function referenced by <i>compar</i> is expected to have two arguments which point to the <i>key</i> object and to an array member, in that order, and which returns zero if the <i>key</i> object matches the array member, and nonzero otherwise.</p>
<p>If <b>lsearch</b>() does not find a matching element, then the <i>key</i> object is inserted at the end of the table, and <i>*n</i> is incremented. In particular, one should know that a matching element exists, or that more room is available.</p> <h2>RETURN VALUE</h2>
<p><b>lfind</b>() returns a pointer to a matching member of the array, or NULL if no match is found. <b>lsearch</b>() returns a pointer to a matching member of the array, or to the newly added member if no match is found.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>lfind (), lsearch ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD. libc-4.6.27.</p> <h2>BUGS</h2>
<p>The naming is unfortunate.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bsearch/">bsearch</a></b>(3), <b><a href="/docs/linux/man/3-hsearch/">hsearch</a></b>(3), <b><a href="/docs/linux/man/3-tsearch/">tsearch</a></b>(3)</p>
