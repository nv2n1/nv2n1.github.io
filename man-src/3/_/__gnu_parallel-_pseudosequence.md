---
title: "__gnu_parallel::_PseudoSequence(3)"
name: "__gnu_parallel-_pseudosequence"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_pseudosequence/"
description: "__gnu_parallel::_PseudoSequence< _Tp, _DifferenceTp > – Sequence that conceptually consists of multiple copies of the same element. The copies are not stored explicitly, of course."
---

<p>__gnu_parallel::_PseudoSequence&lt; _Tp, _DifferenceTp &gt; – Sequence that conceptually consists of multiple copies of the same element. The copies are not stored explicitly, of course.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;base.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _DifferenceTp _DifferenceType
typedef _PseudoSequenceIterator&lt; _Tp, uint64_t &gt; iterator</code></pre><h3>Public Member Functions</h3><p>_PseudoSequence (const _Tp &amp;__val, _DifferenceType __count) Constructor. iterator begin () const Begin iterator. iterator end () const End iterator.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _DifferenceTp&gt;</h3>
<p>class __gnu_parallel::_PseudoSequence&lt; _Tp, _DifferenceTp &gt;&quot;Sequence that conceptually consists of multiple copies of the same element. The copies are not stored explicitly, of course.</p>

<p><b>Parameters</b></p>
<p><i>_Tp</i> Sequence _M_value type.
<br/>
<i>_DifferenceTp</i> Sequence difference type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _DifferenceTp&gt; <b>__gnu_parallel::_PseudoSequence</b>&lt; _Tp, _DifferenceTp &gt;::_PseudoSequence (const _Tp &amp; __val, _DifferenceType __count) [inline]</h3>
<p>Constructor.</p>
<p><b>Parameters</b></p>
<p><i>__val</i> Element of the sequence.
<br/>
<i>__count</i> Number of (virtual) copies.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _DifferenceTp&gt; iterator <b>__gnu_parallel::_PseudoSequence</b>&lt; _Tp, _DifferenceTp &gt;::begin () const [inline]</h3>
<p>Begin iterator.</p> <h3>template&lt;typename _Tp, typename _DifferenceTp&gt; iterator <b>__gnu_parallel::_PseudoSequence</b>&lt; _Tp, _DifferenceTp &gt;::end () const [inline]</h3>
<p>End iterator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
