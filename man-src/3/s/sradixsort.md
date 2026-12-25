---
title: "sradixsort(3)"
name: "sradixsort"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sradixsort/"
description: "radixsort, sradixsort – radix sort"
---

<p><code>radixsort</code>, <code>sradixsort</code> – radix sort</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;limits.h&gt;
  
  #include &lt;stdlib.h&gt; (See
    libbsd(7) for include usage.)
  
  int
  
  radixsort(const
    unsigned char **base, int
    nmemb, const unsigned
    char *table, unsigned
    endbyte);
int
  
  sradixsort(const
    unsigned char **base, int
    nmemb, const unsigned
    char *table, unsigned
    endbyte);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>radixsort</code>() and <code>sradixsort</code>() functions are implementations of radix sort.</p>
<p>These functions sort an <var>nmemb</var> element array of pointers to byte strings, with the initial member of which is referenced by <var>base</var>. The byte strings may contain any values. End of strings is denoted by character which has same weight as user specified value <var>endbyte</var>. <var>endbyte</var> has to be between 0 and 255.</p>
<p>Applications may specify a sort order by providing the <var>table</var> argument. If non-<code>NULL</code>, <var>table</var> must reference an array of <code>UCHAR_MAX</code> + 1 bytes which contains the sort weight of each possible byte value. The end-of-string byte must have a sort weight of 0 or 255 (for sorting in reverse order). More than one byte may have the same sort weight. The <var>table</var> argument is useful for applications which wish to sort different characters equally, for example, providing a table with the same weights for A-Z as for a-z will result in a case-insensitive sort. If <var>table</var> is NULL, the contents of the array are sorted in ascending order according to the ASCII order of the byte strings they reference and <var>endbyte</var> has a sorting weight of 0.</p>
<p>The <code>sradixsort</code>() function is stable, that is, if two elements compare as equal, their order in the sorted array is unchanged. The <code>sradixsort</code>() function uses additional memory sufficient to hold <var>nmemb</var> pointers.</p>
<p>The <code>radixsort</code>() function is not stable, but uses no additional memory.</p>
<p>These functions are variants of most-significant-byte radix sorting; in particular, see D.E. Knuth's Algorithm R and section 5.2.5, exercise 10. They take linear time relative to the number of bytes in the strings.</p> <h2>RETURN VALUES</h2>
<p>The <code>radixsort</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the <var>endbyte</var> element of <var>table</var> is not 0 or 255.</dd>
</dl>
<p>Additionally, the <code>sradixsort</code>() function may fail and set <var>errno</var> for any of the errors specified for the library routine <a href="/docs/linux/man/3-malloc/">malloc</a>(3).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sort/">sort</a>(1), <a href="/docs/linux/man/3-qsort/">qsort</a>(3)</p>

<p><cite>Knuth, D.E., Sorting and Searching, <i>The Art of Computer Programming</i>, Vol. 3, pp. 170-178, 1968.</cite></p>
<p><cite>Paige, R., Three Partition Refinement Algorithms, <i>SIAM J. Comput.</i>, No. 6, Vol. 16, 1987.</cite></p>
<p><cite>McIlroy, P., Computing Systems, <i>Engineering Radix Sort</i>, Vol. 6:1, pp. 5-27, 1993.</cite></p> <h2>HISTORY</h2>
<p>The <code>radixsort</code>() function first appeared in 4.4BSD.</p>
