---
title: "qsort_r(3)"
name: "qsort_r"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qsort_r/"
description: "qsort, qsort_r – sort an array"
---

<p>qsort, qsort_r – sort an array</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
void qsort(size_t n, size_t size;
           void base[n * size], size_t n, size_t size,
           typeof(int (const void [size], const void [size]))
               *compar);
void qsort_r(size_t n, size_t size;
           void base[n * size], size_t n, size_t size,
           typeof(int (const void [size], const void [size], void *))
               *compar,
           void *arg);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>qsort_r():</p><pre><code>    _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>qsort</b>() function sorts an array with <i>n</i> elements of size <i>size</i>. The <i>base</i> argument points to the start of the array.</p>
<p>The contents of the array are sorted in ascending order according to a comparison function pointed to by <i>compar</i>, which is called with two arguments that point to the objects being compared.</p>
<p>The comparison function must return an integer less than, equal to, or greater than zero if the first argument is considered to be respectively less than, equal to, or greater than the second. If two members compare as equal, their order in the sorted array is undefined.</p>
<p>The <b>qsort_r</b>() function is identical to <b>qsort</b>() except that the comparison function <i>compar</i> takes a third argument. A pointer is passed to the comparison function via <i>arg</i>. In this way, the comparison function does not need to use global variables to pass through arbitrary arguments, and is therefore reentrant and safe to use in threads.</p> <h2>RETURN VALUE</h2>
<p>The <b>qsort</b>() and <b>qsort_r</b>() functions return no value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>qsort (), qsort_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>qsort</b>()</dt> 
<dd>C11, POSIX.1-2008.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>qsort</b>()</dt> 
<dd>POSIX.1-2001, C89, SVr4, 4.3BSD.</dd> 
<dt><b>qsort_r</b>()</dt> 
<dd>glibc 2.8.</dd>
</dl> <h2>NOTES</h2>
<p>To compare C strings, the comparison function can call <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3), as shown in the example below.</p> <h2>EXAMPLES</h2>
<p>For one example of use, see the example under <b><a href="/docs/linux/man/3-bsearch/">bsearch</a></b>(3).</p>
<p>Another example is the following program, which sorts the strings given in its command-line arguments:</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
static int
cmpstringp(const void *p1, const void *p2)
{
    /* The actual arguments to this function are &quot;pointers to
       pointers to char&quot;, but strcmp(3) arguments are &quot;pointers
       to char&quot;, hence the following cast plus dereference.  */
    return strcmp(*(const char **) p1, *(const char **) p2);
}
int
main(int argc, char *argv[])
{
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s &lt;string&gt;...\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    qsort(&amp;argv[1], argc - 1, sizeof(char *), cmpstringp);
    for (size_t j = 1; j &lt; argc; j++)
        puts(argv[j]);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sort/">sort</a></b>(1), <b><a href="/docs/linux/man/3-alphasort/">alphasort</a></b>(3), <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3), <b><a href="/docs/linux/man/3-versionsort/">versionsort</a></b>(3)</p>
