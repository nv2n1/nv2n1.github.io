---
title: "__gnu_debug::_Safe_node_sequence(3)"
name: "__gnu_debug-_safe_node_sequence"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_debug-_safe_node_sequence/"
description: "__gnu_debug::_Safe_node_sequence< _Sequence > – Like _Safe_sequence but with a special _M_invalidate_all implementation not invalidating past-the-end iterators. Used by node based sequence."
---

<p>__gnu_debug::_Safe_node_sequence&lt; _Sequence &gt; – Like _Safe_sequence but with a special _M_invalidate_all implementation not invalidating past-the-end iterators. Used by node based sequence.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;safe_sequence.h&gt;</code></pre><p>Inherits __gnu_debug::_Safe_sequence&lt; _Sequence &gt;.</p><p>Inherited by __gnu_debug::_Safe_container&lt; map, _Allocator, __gnu_debug::_Safe_node_sequence &gt;, __gnu_debug::_Safe_container&lt; multimap, _Allocator, __gnu_debug::_Safe_node_sequence &gt;, __gnu_debug::_Safe_container&lt; multiset, _Allocator, __gnu_debug::_Safe_node_sequence &gt;, __gnu_debug::_Safe_container&lt; set, _Allocator, __gnu_debug::_Safe_node_sequence &gt;, and __gnu_debug::_Safe_container&lt; list, _Allocator, __gnu_debug::_Safe_node_sequence &gt;.</p><h3>Public Member Functions</h3><pre><code>template&lt;typename _Predicate&gt; void _M_invalidate_if (_Predicate __pred)
template&lt;typename _Predicate&gt; void _M_transfer_from_if (_Safe_sequence &amp;__from, _Predicate __pred)</code></pre><h3>Public Attributes</h3><p>_Safe_iterator_base * _M_const_iterators The list of constant iterators that reference this container. _Safe_iterator_base * _M_iterators The list of mutable iterators that reference this container. unsigned int _M_version The container version number. This number may never be 0.</p><h3>Protected Member Functions</h3><p>void _M_detach_all () void _M_detach_singular () __gnu_cxx::__mutex &amp; _M_get_mutex () throw () void _M_invalidate_all () void _M_invalidate_all () const void _M_revalidate_singular () void _M_swap (_Safe_sequence_base &amp;__x) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Sequence&gt;</h3>
<p>class __gnu_debug::_Safe_node_sequence&lt; _Sequence &gt;&quot;Like _Safe_sequence but with a special _M_invalidate_all implementation not invalidating past-the-end iterators. Used by node based sequence.</p> <h2>Member Function Documentation</h2> <h3>void __gnu_debug::_Safe_sequence_base::_M_detach_all () [protected], [inherited]</h3>
<p>Detach all iterators, leaving them singular.</p>
<p>Referenced by <b>~_Safe_sequence_base()</b>.</p> <h3>void __gnu_debug::_Safe_sequence_base::_M_detach_singular () [protected], [inherited]</h3>
<p>Detach all singular iterators.</p>
<p><b>Postcondition</b></p>
<p>for all iterators i attached to this sequence, i-&gt;_M_version == _M_version.</p> <h3>__gnu_cxx::__mutex &amp; __gnu_debug::_Safe_sequence_base::_M_get_mutex () [protected], [inherited]</h3>
<p>For use in _Safe_sequence.</p>
<p>Referenced by <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_unordered_container&lt; _Container &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_unordered_container&lt; _Container &gt;::_M_invalidate_local_if()</b>, and <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>.</p> <h3>void __gnu_debug::_Safe_sequence_base::_M_invalidate_all () const [inline], [protected], [inherited]</h3>
<p>Invalidates all iterators.</p>
<p>References <b>_M_invalidate_all()</b>, and <b>_M_version</b>.</p>
<p>Referenced by <b>_M_invalidate_all()</b>.</p> <h3>template&lt;typename _Sequence&gt; template&lt;typename _Predicate&gt; void <b>__gnu_debug::_Safe_sequence</b>&lt; _Sequence &gt;::_M_invalidate_if (_Predicate __pred) [inherited]</h3>
<p>Invalidates all iterators x that reference this sequence, are not singular, and for which __pred(x) returns true. __pred will be invoked with the normal iterators nested in the safe ones.</p>
<p>References <b>__gnu_debug::_Safe_sequence_base::_M_const_iterators</b>, <b>__gnu_debug::_Safe_sequence_base::_M_get_mutex()</b>, and <b>__gnu_debug::_Safe_sequence_base::_M_iterators</b>.</p> <h3>void __gnu_debug::_Safe_sequence_base::_M_revalidate_singular () [protected], [inherited]</h3>
<p>Revalidates all attached singular iterators. This method may be used to validate iterators that were invalidated before (but for some reason, such as an exception, need to become valid again).</p> <h3>void __gnu_debug::_Safe_sequence_base::_M_swap (_Safe_sequence_base &amp; __x) [protected], [noexcept], [inherited]</h3>
<p>Swap this sequence with the given sequence. This operation also swaps ownership of the iterators, so that when the operation is complete all iterators that originally referenced one container now reference the other container.</p> <h3>template&lt;typename _Sequence&gt; template&lt;typename _Predicate&gt; void <b>__gnu_debug::_Safe_sequence</b>&lt; _Sequence &gt;::_M_transfer_from_if (<b>_Safe_sequence</b>&lt; _Sequence &gt; &amp; __from, _Predicate __pred) [inherited]</h3>
<p>Transfers all iterators x that reference from sequence, are not singular, and for which __pred(x) returns true. __pred will be invoked with the normal iterators nested in the safe ones.</p>
<p>References <b>std::__addressof()</b>, <b>__gnu_debug::_Safe_sequence_base::_M_const_iterators</b>, <b>__gnu_debug::_Safe_sequence_base::_M_get_mutex()</b>, <b>__gnu_debug::_Safe_sequence_base::_M_iterators</b>, <b>__gnu_debug::_Safe_iterator_base::_M_next</b>, <b>__gnu_debug::_Safe_iterator_base::_M_prior</b>, <b>__gnu_debug::_Safe_iterator_base::_M_sequence</b>, <b>__gnu_debug::_Safe_iterator_base::_M_version</b>, and <b>__gnu_debug::_Safe_sequence_base::_M_version</b>.</p> <h2>Member Data Documentation</h2> <h3><b>_Safe_iterator_base</b>* __gnu_debug::_Safe_sequence_base::_M_const_iterators [inherited]</h3>
<p>The list of constant iterators that reference this container.</p>
<p>Referenced by <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_unordered_container&lt; _Container &gt;::_M_invalidate_if()</b>, and <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>.</p> <h3><b>_Safe_iterator_base</b>* __gnu_debug::_Safe_sequence_base::_M_iterators [inherited]</h3>
<p>The list of mutable iterators that reference this container.</p>
<p>Referenced by <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_unordered_container&lt; _Container &gt;::_M_invalidate_if()</b>, and <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>.</p> <h3>unsigned int __gnu_debug::_Safe_sequence_base::_M_version [mutable], [inherited]</h3>
<p>The container version number. This number may never be 0.</p>
<p>Referenced by <b>_M_invalidate_all()</b>, <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
