---
title: "__gnu_parallel::_GuardedIterator(3)"
name: "__gnu_parallel-_guardediterator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_guardediterator/"
description: "__gnu_parallel::_GuardedIterator< _RAIter, _Compare > – _Iterator wrapper supporting an implicit supremum at the end of the sequence, dominating all comparisons."
---

<p>__gnu_parallel::_GuardedIterator&lt; _RAIter, _Compare &gt; – _Iterator wrapper supporting an implicit supremum at the end of the sequence, dominating all comparisons.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;multiway_merge.h&gt;</code></pre><h3>Public Member Functions</h3><p>_GuardedIterator (_RAIter __begin, _RAIter __end, _Compare &amp;__comp) Constructor. Sets iterator to beginning of sequence. operator _RAIter () const Convert to wrapped iterator. std::iterator_traits&lt; _RAIter &gt;::value_type &amp; operator* () const Dereference operator. _GuardedIterator&lt; _RAIter, _Compare &gt; &amp; operator++ () Pre-increment operator.</p><h3>Friends</h3><p>bool operator&lt; (const _GuardedIterator&lt; _RAIter, _Compare &gt; &amp;__bi1, const _GuardedIterator&lt; _RAIter, _Compare &gt; &amp;__bi2) Compare two elements referenced by guarded iterators. bool operator&lt;= (const _GuardedIterator&lt; _RAIter, _Compare &gt; &amp;__bi1, const _GuardedIterator&lt; _RAIter, _Compare &gt; &amp;__bi2) Compare two elements referenced by guarded iterators.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RAIter, typename _Compare&gt;</h3>
<p>class __gnu_parallel::_GuardedIterator&lt; _RAIter, _Compare &gt;&quot;_Iterator wrapper supporting an implicit supremum at the end of the sequence, dominating all comparisons.</p>
<p>The implicit supremum comes with a performance cost.</p>

<p>Deriving from _RAIter is not possible since _RAIter need not be a class.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _RAIter, typename _Compare&gt; <b>__gnu_parallel::_GuardedIterator</b>&lt; _RAIter, _Compare &gt;::_GuardedIterator (_RAIter __begin, _RAIter __end, _Compare &amp; __comp) [inline]</h3>
<p>Constructor. Sets iterator to beginning of sequence.</p>
<p><b>Parameters</b></p>
<p><i>__begin</i> Begin iterator of sequence.
<br/>
<i>__end</i> End iterator of sequence.
<br/>
<i>__comp</i> Comparator provided for associated overloaded compare operators.</p>
<p>Referenced by <b>operator&lt;</b>, and <b>operator&lt;=</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RAIter, typename _Compare&gt; <b>__gnu_parallel::_GuardedIterator</b>&lt; _RAIter, _Compare &gt;::operator _RAIter () const [inline]</h3>
<p>Convert to wrapped iterator.</p>
<p><b>Returns</b></p>
<p>Wrapped iterator.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; <b>std::iterator_traits</b>&lt; _RAIter &gt;::value_type &amp; <b>__gnu_parallel::_GuardedIterator</b>&lt; _RAIter, _Compare &gt;::operator* () const [inline]</h3>
<p>Dereference operator.</p>
<p><b>Returns</b></p>
<p>Referenced element.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; <b>_GuardedIterator</b>&lt; _RAIter, _Compare &gt; &amp; <b>__gnu_parallel::_GuardedIterator</b>&lt; _RAIter, _Compare &gt;::operator++ () [inline]</h3>
<p>Pre-increment operator.</p>
<p><b>Returns</b></p>
<p>This.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RAIter, typename _Compare&gt; bool operator&lt; (const <b>_GuardedIterator</b>&lt; _RAIter, _Compare &gt; &amp; __bi1, const <b>_GuardedIterator</b>&lt; _RAIter, _Compare &gt; &amp; __bi2) [friend]</h3>
<p>Compare two elements referenced by guarded iterators.</p>
<p><b>Parameters</b></p>
<p><i>__bi1</i> First iterator.
<br/>
<i>__bi2</i> Second iterator.</p>
<p><b>Returns</b></p>
<p>true if less.</p>
<p>References <b>_GuardedIterator()</b>.</p> <h3>template&lt;typename _RAIter, typename _Compare&gt; bool operator&lt;= (const <b>_GuardedIterator</b>&lt; _RAIter, _Compare &gt; &amp; __bi1, const <b>_GuardedIterator</b>&lt; _RAIter, _Compare &gt; &amp; __bi2) [friend]</h3>
<p>Compare two elements referenced by guarded iterators.</p>
<p><b>Parameters</b></p>
<p><i>__bi1</i> First iterator.
<br/>
<i>__bi2</i> Second iterator.</p>
<p><b>Returns</b></p>
<p>True if less equal.</p>
<p>References <b>_GuardedIterator()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
