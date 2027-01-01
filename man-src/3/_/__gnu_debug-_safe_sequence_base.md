---
title: "__gnu_debug::_Safe_sequence_base(3)"
name: "__gnu_debug-_safe_sequence_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_debug-_safe_sequence_base/"
description: "__gnu_debug::_Safe_sequence_base – Base class that supports tracking of iterators that reference a sequence."
---

<p>__gnu_debug::_Safe_sequence_base – Base class that supports tracking of iterators that reference a sequence.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;safe_base.h&gt;</code></pre><p>Inherited by __gnu_debug::_Safe_sequence&lt; _SafeSequence &gt;, __gnu_debug::_Safe_sequence&lt; basic_string&lt; _CharT, std::char_traits&lt; _CharT &gt;, std::allocator&lt; _CharT &gt; &gt; &gt;, __gnu_debug::_Safe_sequence&lt; deque&lt; _Tp, std::allocator&lt; _Tp &gt; &gt; &gt;, __gnu_debug::_Safe_sequence&lt; _SafeContainer &gt;, __gnu_debug::_Safe_sequence&lt; list&lt; _Tp, std::allocator&lt; _Tp &gt; &gt; &gt;, __gnu_debug::_Safe_sequence&lt; map&lt; _Key, _Tp, std::less&lt; _Key &gt;, std::allocator&lt; std::pair&lt; const _Key, _Tp &gt; &gt; &gt; &gt;, __gnu_debug::_Safe_sequence&lt; multimap&lt; _Key, _Tp, std::less&lt; _Key &gt;, std::allocator&lt; std::pair&lt; const _Key, _Tp &gt; &gt; &gt; &gt;, __gnu_debug::_Safe_sequence&lt; multiset&lt; _Key, std::less&lt; _Key &gt;, std::allocator&lt; _Key &gt; &gt; &gt;, __gnu_debug::_Safe_sequence&lt; set&lt; _Key, std::less&lt; _Key &gt;, std::allocator&lt; _Key &gt; &gt; &gt;, __gnu_debug::_Safe_sequence&lt; vector&lt; _Tp, std::allocator&lt; _Tp &gt; &gt; &gt;, __gnu_debug::_Safe_sequence&lt; _Sequence &gt;, and __gnu_debug::_Safe_unordered_container_base.</p><h3>Public Attributes</h3><p>_Safe_iterator_base * _M_const_iterators The list of constant iterators that reference this container. _Safe_iterator_base * _M_iterators The list of mutable iterators that reference this container. unsigned int _M_version The container version number. This number may never be 0.</p><h3>Protected Member Functions</h3><p>_Safe_sequence_base (_Safe_sequence_base &amp;&amp;__seq) noexcept _Safe_sequence_base (const _Safe_sequence_base &amp;) noexcept ~_Safe_sequence_base () void _M_detach_all () void _M_detach_singular () __gnu_cxx::__mutex &amp; _M_get_mutex () throw () void _M_invalidate_all () const void _M_revalidate_singular () void _M_swap (_Safe_sequence_base &amp;__x) noexcept</p><h3>Friends</h3><p>class _Safe_iterator_base</p><h2>Detailed Description</h2>
<p>Base class that supports tracking of iterators that reference a sequence.</p>
<p>The _Safe_sequence_base class provides basic support for tracking iterators into a sequence. Sequences that track iterators must derived from _Safe_sequence_base publicly, so that safe iterators (which inherit _Safe_iterator_base) can attach to them. This class contains two linked lists of iterators, one for constant iterators and one for mutable iterators, and a version number that allows very fast invalidation of all iterators that reference the container.</p>

<p>This class must ensure that no operation on it may throw an exception, otherwise <i>safe</i> sequences may fail to provide the exception-safety guarantees required by the C++ standard.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_debug::_Safe_sequence_base::~_Safe_sequence_base () [inline], [protected]</h3>
<p>Notify all iterators that reference this sequence that the sequence is being destroyed.</p>
<p>References <b>_M_detach_all()</b>.</p> <h2>Member Function Documentation</h2> <h3>void __gnu_debug::_Safe_sequence_base::_M_detach_all () [protected]</h3>
<p>Detach all iterators, leaving them singular.</p>
<p>Referenced by <b>~_Safe_sequence_base()</b>.</p> <h3>void __gnu_debug::_Safe_sequence_base::_M_detach_singular () [protected]</h3>
<p>Detach all singular iterators.</p>
<p><b>Postcondition</b></p>
<p>for all iterators i attached to this sequence, i-&gt;_M_version == _M_version.</p> <h3>__gnu_cxx::__mutex &amp; __gnu_debug::_Safe_sequence_base::_M_get_mutex () [protected]</h3>
<p>For use in _Safe_sequence.</p>
<p>Referenced by <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_unordered_container&lt; _Container &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_unordered_container&lt; _Container &gt;::_M_invalidate_local_if()</b>, and <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>.</p> <h3>void __gnu_debug::_Safe_sequence_base::_M_invalidate_all () const [inline], [protected]</h3>
<p>Invalidates all iterators.</p>
<p>References <b>_M_invalidate_all()</b>, and <b>_M_version</b>.</p>
<p>Referenced by <b>_M_invalidate_all()</b>.</p> <h3>void __gnu_debug::_Safe_sequence_base::_M_revalidate_singular () [protected]</h3>
<p>Revalidates all attached singular iterators. This method may be used to validate iterators that were invalidated before (but for some reason, such as an exception, need to become valid again).</p> <h3>void __gnu_debug::_Safe_sequence_base::_M_swap (_Safe_sequence_base &amp; __x) [protected], [noexcept]</h3>
<p>Swap this sequence with the given sequence. This operation also swaps ownership of the iterators, so that when the operation is complete all iterators that originally referenced one container now reference the other container.</p> <h2>Member Data Documentation</h2> <h3>_Safe_iterator_base* __gnu_debug::_Safe_sequence_base::_M_const_iterators</h3>
<p>The list of constant iterators that reference this container.</p>
<p>Referenced by <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_unordered_container&lt; _Container &gt;::_M_invalidate_if()</b>, and <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>.</p> <h3>_Safe_iterator_base* __gnu_debug::_Safe_sequence_base::_M_iterators</h3>
<p>The list of mutable iterators that reference this container.</p>
<p>Referenced by <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_unordered_container&lt; _Container &gt;::_M_invalidate_if()</b>, and <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>.</p> <h3>unsigned int __gnu_debug::_Safe_sequence_base::_M_version [mutable]</h3>
<p>The container version number. This number may never be 0.</p>
<p>Referenced by <b>_M_invalidate_all()</b>, <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
