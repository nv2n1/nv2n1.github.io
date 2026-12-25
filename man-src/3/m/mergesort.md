---

title: "mergesort(3)"
name: "mergesort"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mergesort/"
description: "heapsort, mergesort – sort functions"
---

<p><code>heapsort</code>, <code>mergesort</code> – sort functions</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;stdlib.h&gt; (See libbsd(7)
    for include usage.)
  
  int
  
  heapsort(void *base,
    size_t nmemb, size_t size,
    int (*compar)(const void *, const void *));
int
  
  mergesort(void *base,
    size_t nmemb, size_t size,
    int (*compar)(const void *, const void *));</code></pre><h2>DESCRIPTION</h2>
<p>The <code>heapsort</code>() function is a modified selection sort. The <code>mergesort</code>() function is a modified merge sort with exponential search intended for sorting data with pre-existing order.</p>
<p>The <code>heapsort</code>() function sorts an array of <var>nmemb</var> objects, the initial member of which is pointed to by <var>base</var>. The size of each object is specified by <var>size</var>. The <code>mergesort</code>() function behaves similarly, but <i>requires</i> that <var>size</var> be greater than “sizeof(void *) / 2”.</p>
<p>The contents of the array <var>base</var> are sorted in ascending order according to a comparison function pointed to by <var>compar</var>, which requires two arguments pointing to the objects being compared.</p>
<p>The comparison function must return an integer less than, equal to, or greater than zero if the first argument is considered to be respectively less than, equal to, or greater than the second.</p>
<p>The algorithm implemented by <code>heapsort</code>() is <i>not</i> stable, that is, if two members compare as equal, their order in the sorted array is undefined. The <code>mergesort</code>() algorithm is stable.</p>
<p>The <code>heapsort</code>() function is an implementation of J.W.J. William's “heapsort” algorithm, a variant of selection sorting; in particular, see D.E. Knuth's Algorithm H. <b>Heapsort</b> takes O N lg N worst-case time. Its <i>only</i> advantage over <code>qsort</code>() is that it uses almost no additional memory; while <code>qsort</code>() does not allocate memory, it is implemented using recursion.</p>
<p>The function <code>mergesort</code>() requires additional memory of size <var>nmemb *</var> <var>size</var> bytes; it should be used only when space is not at a premium. The <code>mergesort</code>() function is optimized for data with pre-existing order; its worst case time is O N lg N; its best case is O N.</p>
<p>Normally, <code>qsort</code>() is faster than <code>mergesort</code>() is faster than <code>heapsort</code>(). Memory availability and pre-existing order in the data can make this untrue.</p> <h2>RETURN VALUES</h2>
<p>The <code>heapsort</code>() and <code>mergesort</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>heapsort</code>() and <code>mergesort</code>() functions succeed unless:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>size</var> argument is zero, or, the <var>size</var> argument to <code>mergesort</code>() is less than “sizeof(void *) / 2”.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The <code>heapsort</code>() or <code>mergesort</code>() functions were unable to allocate memory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sort/">sort</a>(1), <a href="/docs/linux/man/3-radixsort/">radixsort</a>(3bsd)</p>
<p><cite>Williams, J.W.J, Heapsort, <i>Communications of the ACM</i>, 7:1, pp. 347-348, 1964.</cite></p>
<p><cite>Knuth, D.E., Sorting and Searching, <i>The Art of Computer Programming</i>, Vol. 3, pp. 114-123, 145-149, 1968.</cite></p>
<p><cite>McIlroy, P.M., Optimistic Sorting and Information Theoretic Complexity, <i>Fourth Annual ACM-SIAM Symposium on Discrete Algorithms</i>, January 1992.</cite></p>
<p><cite>Bentley, J.L. and McIlroy, M.D., Engineering a Sort Function, <i>Software--Practice and Experience</i>, Vol. 23(11), pp. 1249-1265, November 1993.</cite></p>
