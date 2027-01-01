---
title: "__gnu_parallel::_PseudoSequenceIterator(3)"
name: "__gnu_parallel-_pseudosequenceiterator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_pseudosequenceiterator/"
description: "__gnu_parallel::_PseudoSequenceIterator< _Tp, _DifferenceTp > – _Iterator associated with __gnu_parallel::_PseudoSequence. If features the usual random-access iterator functionality."
---

<p>__gnu_parallel::_PseudoSequenceIterator&lt; _Tp, _DifferenceTp &gt; – _Iterator associated with __gnu_parallel::_PseudoSequence. If features the usual random-access iterator functionality.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;base.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _DifferenceTp _DifferenceType</code></pre><h3>Public Member Functions</h3><p>_PseudoSequenceIterator (const _Tp &amp;__val, _DifferenceType __pos) bool operator!= (const _PseudoSequenceIterator &amp;__i2) const _Tp &amp; operator* () const _PseudoSequenceIterator &amp; operator++ () _PseudoSequenceIterator operator++ (int) _DifferenceType operator- (const _PseudoSequenceIterator &amp;__i2) bool operator== (const _PseudoSequenceIterator &amp;__i2) const _Tp &amp; operator[] (_DifferenceType) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _DifferenceTp&gt;</h3>
<p>class __gnu_parallel::_PseudoSequenceIterator&lt; _Tp, _DifferenceTp &gt;&quot;_Iterator associated with __gnu_parallel::_PseudoSequence. If features the usual random-access iterator functionality.</p>

<p><b>Parameters</b></p>
<p><i>_Tp</i> Sequence _M_value type.
<br/>
<i>_DifferenceTp</i> Sequence difference type.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
