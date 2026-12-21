---

title: "bsearch(3)"
name: "bsearch"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bsearch/"
description: "bsearch – binary search of a sorted array"
---

<p>bsearch – binary search of a sorted array</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
void *bsearch(size_t n, size_t size;
              const void key[size], const void base[size * n],
              size_t n, size_t size,
              typeof(int (const void [size], const void [size]))
                  *compar);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>bsearch</b>() function searches an array of <i>n</i> objects, the initial member of which is pointed to by <i>base</i>, for a member that matches the object pointed to by <i>key</i>. The size of each member of the array is specified by <i>size</i>.</p>
<p>The contents of the array should be in ascending sorted order according to the comparison function referenced by <i>compar</i>. The <i>compar</i> routine is expected to have two arguments which point to the <i>key</i> object and to an array member, in that order, and should return an integer less than, equal to, or greater than zero if the <i>key</i> object is found, respectively, to be less than, to match, or be greater than the array member.</p> <h2>RETURN VALUE</h2>
<p>The <b>bsearch</b>() function returns a pointer to a matching member of the array, or NULL if no match is found. If there are multiple elements that match the key, the element returned is unspecified.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>bsearch ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, C99, SVr4, 4.3BSD.</p> <h2>EXAMPLES</h2>
<p>The example below first sorts an array of structures using <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3), then retrieves desired elements using <b>bsearch</b>().</p>

<pre>#include &lt;stdcountof.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
struct mi {
    int         nr;
    const char  *name;
};
static struct mi  months[] = {
    { 1, &quot;jan&quot; }, { 2, &quot;feb&quot; }, { 3, &quot;mar&quot; }, { 4, &quot;apr&quot; },
    { 5, &quot;may&quot; }, { 6, &quot;jun&quot; }, { 7, &quot;jul&quot; }, { 8, &quot;aug&quot; },
    { 9, &quot;sep&quot; }, {10, &quot;oct&quot; }, {11, &quot;nov&quot; }, {12, &quot;dec&quot; }
};
static int
compmi(const void *m1, const void *m2)
{
    const struct mi *mi1 = m1;
    const struct mi *mi2 = m2;
    return strcmp(mi1-&gt;name, mi2-&gt;name);
}
int
main(int argc, char *argv[])
{
    qsort(months, countof(months), sizeof(months[0]), compmi);
    for (size_t i = 1; i &lt; argc; i++) {
        struct mi key;
        struct mi *res;
        key.name = argv[i];
        res = bsearch(&amp;key, months, countof(months),
                      sizeof(months[0]), compmi);
        if (res == NULL)
            printf(&quot;'%s': unknown month\n&quot;, argv[i]);
        else
            printf(&quot;%s: month #%d\n&quot;, res-&gt;name, res-&gt;nr);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-hsearch/">hsearch</a></b>(3), <b><a href="/docs/linux/man/3-lsearch/">lsearch</a></b>(3), <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3), <b><a href="/docs/linux/man/3-tsearch/">tsearch</a></b>(3)</p>
