---
title: "__gnu_parallel::_IteratorTriple(3)"
name: "__gnu_parallel-_iteratortriple"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_iteratortriple/"
description: "__gnu_parallel::_IteratorTriple< _Iterator1, _Iterator2, _Iterator3, _IteratorCategory > – A triple of iterators. The usual iterator operations are applied to all three child iterators."
---

<p>__gnu_parallel::_IteratorTriple&lt; _Iterator1, _Iterator2, _Iterator3, _IteratorCategory &gt; – A triple of iterators. The usual iterator operations are applied to all three child iterators.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iterator.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::iterator_traits&lt; _Iterator1 &gt;::difference_type difference_type
typedef _IteratorCategory iterator_category
typedef _IteratorTriple * pointer
typedef _IteratorTriple &amp; reference
typedef void value_type</code></pre><h3>Public Member Functions</h3><pre><code>_IteratorTriple (const _Iterator1 &amp;__first, const _Iterator2 &amp;__second, const _Iterator3 &amp;__third)
operator _Iterator3 () const
_IteratorTriple operator+ (difference_type __delta) const
_IteratorTriple &amp; operator++ ()
const _IteratorTriple operator++ (int)
difference_type operator- (const _IteratorTriple &amp;__other) const
_IteratorTriple &amp; operator-- ()
const _IteratorTriple operator-- (int)
_IteratorTriple &amp; operator= (const _IteratorTriple &amp;__other)</code></pre><h3>Public Attributes</h3><p>_Iterator1 _M_first _Iterator2 _M_second _Iterator3 _M_third</p><h2>Detailed Description</h2> <h3>template&lt;typename _Iterator1, typename _Iterator2, typename _Iterator3, typename _IteratorCategory&gt;</h3>
<p>class __gnu_parallel::_IteratorTriple&lt; _Iterator1, _Iterator2, _Iterator3, _IteratorCategory &gt;&quot;A triple of iterators. The usual iterator operations are applied to all three child iterators.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
