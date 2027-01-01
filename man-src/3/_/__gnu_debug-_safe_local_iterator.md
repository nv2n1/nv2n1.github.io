---
title: "__gnu_debug::_Safe_local_iterator(3)"
name: "__gnu_debug-_safe_local_iterator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_debug-_safe_local_iterator/"
description: "__gnu_debug::_Safe_local_iterator< _Iterator, _Sequence > – Safe iterator wrapper."
---

<p>__gnu_debug::_Safe_local_iterator&lt; _Iterator, _Sequence &gt; – Safe iterator wrapper.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;safe_local_iterator.h&gt;</code></pre><p>Inherits .</p><h3>Public Types</h3><pre><code>typedef _Traits::difference_type difference_type
typedef _Traits::iterator_category iterator_category
typedef _Iterator iterator_type
typedef _Traits::pointer pointer
typedef _Traits::reference reference
typedef _Traits::value_type value_type</code></pre><h3>Public Member Functions</h3><p>_Safe_local_iterator () noexcept _Safe_local_iterator (_Iterator __i, const _Safe_sequence_base *__cont) Safe iterator construction from an unsafe iterator and its sequence. _Safe_local_iterator (_Safe_local_iterator &amp;&amp;__x) noexcept Move construction. _Safe_local_iterator (const _Safe_local_iterator &amp;__x) noexcept Copy construction. template&lt;typename _MutableIterator&gt; _Safe_local_iterator (const _Safe_local_iterator&lt; _MutableIterator, typename __gnu_cxx::__enable_if&lt; _IsConstant::__value &amp;&amp;std::__are_same&lt; _MutableIterator, _OtherIterator &gt;::__value, _Sequence &gt;::__type &gt; &amp;__x) noexcept Converting constructor from a mutable iterator to a constant iterator. void _M_attach (_Safe_sequence_base *__seq) void _M_attach_single (_Safe_sequence_base *__seq) bool _M_attached_to (const _Safe_sequence_base *__seq) const bool _M_can_compare (const _Safe_iterator_base &amp;__x) const throw () bool _M_dereferenceable () const Is the iterator dereferenceable? _Distance_traits&lt; _Iterator &gt;::__type _M_get_distance_to (const _Safe_local_iterator &amp;__rhs) const __gnu_cxx::__conditional_type&lt; _IsConstant::__value, const_Sequence *, _Sequence * &gt;::__type _M_get_sequence () const template&lt;typename _Other&gt; bool _M_in_same_bucket (const _Safe_local_iterator&lt; _Other, _Sequence &gt; &amp;__other) const Is this iterator part of the same bucket as the other one? bool _M_incrementable () const Is the iterator incrementable? void _M_invalidate () bool _M_is_begin () const Is this iterator equal to the sequence's begin(bucket) iterator? bool _M_is_end () const Is this iterator equal to the sequence's end(bucket) iterator? void _M_reset () throw () bool _M_singular () const throw () void _M_unlink () throw () bool _M_valid_range (const _Safe_local_iterator &amp;__rhs, std::pair&lt; difference_type, _Distance_precision &gt; &amp;__dist_info) const const _Iterator &amp; base () const noexcept _Iterator &amp; base () noexcept Return the underlying iterator. size_type bucket () const Return the bucket. operator _Iterator () const Conversion to underlying non-debug iterator to allow better interaction with non-debug containers. reference operator* () const Iterator dereference. _Safe_local_iterator &amp; operator++ () Iterator preincrement. _Safe_local_iterator operator++ (int) Iterator postincrement. pointer operator-&gt; () const Iterator dereference. _Safe_local_iterator &amp; operator= (_Safe_local_iterator &amp;&amp;__x) noexcept Move assignment. _Safe_local_iterator &amp; operator= (const _Safe_local_iterator &amp;__x) Copy assignment.</p><h3>Static Public Member Functions</h3><p>static constexpr bool _S_constant () Determine if this is a constant iterator.</p><h3>Public Attributes</h3><p>_Safe_iterator_base * _M_next _Safe_iterator_base * _M_prior _Safe_sequence_base * _M_sequence unsigned int _M_version</p><h3>Protected Member Functions</h3><pre><code>void _M_attach (_Safe_sequence_base *__seq, bool __constant)
void _M_attach_single (_Safe_sequence_base *__seq, bool __constant) throw ()
void _M_detach ()
void _M_detach_single () throw ()
_Safe_unordered_container_base * _M_get_container () const noexcept
__gnu_cxx::__mutex &amp; _M_get_mutex () throw ()</code></pre><h3>Friends</h3><p>bool operator!= (const _Self &amp;__lhs, const _OtherSelf &amp;__rhs) noexcept bool operator!= (const _Self &amp;__lhs, const _Self &amp;__rhs) noexcept bool operator== (const _Self &amp;__lhs, const _OtherSelf &amp;__rhs) noexcept bool operator== (const _Self &amp;__lhs, const _Self &amp;__rhs) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Iterator, typename _Sequence&gt;</h3>
<p>class __gnu_debug::_Safe_local_iterator&lt; _Iterator, _Sequence &gt;&quot;Safe iterator wrapper.</p>
<p>The class template _Safe_local_iterator is a wrapper around an iterator that tracks the iterator's movement among sequences and checks that operations performed on the &quot;safe&quot; iterator are legal. In additional to the basic iterator operations (which are validated, and then passed to the underlying iterator), _Safe_local_iterator has member functions for iterator invalidation, attaching/detaching the iterator from sequences, and querying the iterator's state.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Iterator, typename _Sequence&gt; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_Safe_local_iterator () [inline], [noexcept]</h3>
<p><b>Postcondition</b></p>
<p>the iterator is singular and unattached</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_Safe_local_iterator (_Iterator __i, const <b>_Safe_sequence_base</b> * __cont) [inline]</h3>
<p>Safe iterator construction from an unsafe iterator and its sequence.</p>
<p><b>Precondition</b></p>
<p>seq is not NULL</p>
<p><b>Postcondition</b></p>
<p>this is not singular</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_Safe_local_iterator (const _Safe_local_iterator&lt; _Iterator, _Sequence &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Copy construction.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_Safe_local_iterator (_Safe_local_iterator&lt; _Iterator, _Sequence &gt; &amp;&amp; __x) [inline], [noexcept]</h3>
<p>Move construction.</p>
<p><b>Postcondition</b></p>
<p>__x is singular and unattached</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; template&lt;typename _MutableIterator&gt; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_Safe_local_iterator (const _Safe_local_iterator&lt; _MutableIterator, typename __gnu_cxx::__enable_if&lt; _IsConstant::__value &amp;&amp;std::__are_same&lt; _MutableIterator, _OtherIterator &gt;::__value, _Sequence &gt;::__type &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Converting constructor from a mutable iterator to a constant iterator.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Iterator, typename _Sequence&gt; void <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_M_attach (<b>_Safe_sequence_base</b> * __seq) [inline]</h3>
<p>Attach iterator to the given sequence.</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_Safe_local_iterator()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_Safe_local_iterator()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_Safe_local_iterator()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>void __gnu_debug::_Safe_local_iterator_base::_M_attach (_Safe_sequence_base * __seq, bool __constant) [protected], [inherited]</h3>
<p>Attaches this iterator to the given container, detaching it from whatever container it was attached to originally. If the new container is the NULL pointer, the iterator is left unattached.</p>
<p>References <b>_M_attach()</b>.</p>
<p>Referenced by <b>_Safe_local_iterator_base()</b>, <b>_Safe_local_iterator_base()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_attach()</b>, and <b>_M_attach()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; void <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_M_attach_single (<b>_Safe_sequence_base</b> * __seq) [inline]</h3>
<p>Likewise, but not thread-safe.</p> <h3>void __gnu_debug::_Safe_local_iterator_base::_M_attach_single (_Safe_sequence_base * __seq, bool __constant) [protected], [inherited]</h3>
<p>Likewise, but not thread-safe.</p>
<p>References <b>_M_attach_single()</b>.</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_attach_single()</b>, and <b>_M_attach_single()</b>.</p> <h3>bool __gnu_debug::_Safe_iterator_base::_M_attached_to (const _Safe_sequence_base * __seq) const [inline], [inherited]</h3>
<p>Determines if we are attached to the given sequence.</p>
<p>References <b>_M_attached_to()</b>, and <b>_M_sequence</b>.</p>
<p>Referenced by <b>_M_attached_to()</b>.</p> <h3>bool __gnu_debug::_Safe_iterator_base::_M_can_compare (const <b>_Safe_iterator_base</b> &amp; __x) const [inherited]</h3>
<p>Can we compare this iterator to the given iterator __x? Returns true if both iterators are nonsingular and reference the same sequence.</p>
<p>References <b>_Safe_iterator_base()</b>, and <b>_M_can_compare()</b>.</p>
<p>Referenced by <b>_M_can_compare()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; bool <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_M_dereferenceable () const [inline]</h3>
<p>Is the iterator dereferenceable?</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator*()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator-&gt;()</b>.</p> <h3>void __gnu_debug::_Safe_local_iterator_base::_M_detach () [protected], [inherited]</h3>
<p>Detach the iterator for whatever container it is attached to, if any.</p>
<p>References <b>_M_detach()</b>.</p>
<p>Referenced by <b>_M_detach()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>void __gnu_debug::_Safe_local_iterator_base::_M_detach_single () [protected], [inherited]</h3>
<p>Likewise, but not thread-safe.</p>
<p>References <b>_M_detach_single()</b>.</p>
<p>Referenced by <b>_M_detach_single()</b>.</p> <h3>__gnu_cxx::__mutex &amp; __gnu_debug::_Safe_iterator_base::_M_get_mutex () [protected], [inherited]</h3>
<p>For use in _Safe_iterator.</p>
<p>Referenced by <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::operator++()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::operator++()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::operator=()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::operator=()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; template&lt;typename _Other&gt; bool <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_M_in_same_bucket (const _Safe_local_iterator&lt; _Other, _Sequence &gt; &amp; __other) const [inline]</h3>
<p>Is this iterator part of the same bucket as the other one?</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; bool <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_M_incrementable () const [inline]</h3>
<p>Is the iterator incrementable?</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>.</p> <h3>void __gnu_debug::_Safe_iterator_base::_M_invalidate () [inline], [inherited]</h3>
<p>Invalidate the iterator, making it singular.</p>
<p>References <b>_M_invalidate()</b>, and <b>_M_version</b>.</p>
<p>Referenced by <b>_M_invalidate()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; bool <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_M_is_begin () const [inline]</h3>
<p>Is this iterator equal to the sequence's begin(bucket) iterator?</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; bool <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_M_is_end () const [inline]</h3>
<p>Is this iterator equal to the sequence's end(bucket) iterator?</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_dereferenceable()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_incrementable()</b>.</p> <h3>void __gnu_debug::_Safe_iterator_base::_M_reset () [inherited]</h3>
<p>Reset all member variables</p> <h3>bool __gnu_debug::_Safe_iterator_base::_M_singular () const [inherited]</h3>
<p>Is this iterator singular?</p>
<p>Referenced by <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::_Safe_iterator()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_Safe_local_iterator()</b>, <b>__gnu_debug::__check_singular_aux()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::_M_dereferenceable()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_dereferenceable()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::_M_incrementable()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_incrementable()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>void __gnu_debug::_Safe_iterator_base::_M_unlink () [inline], [inherited]</h3>
<p>Unlink itself</p>
<p>References <b>_M_next</b>, <b>_M_prior</b>, and <b>_M_unlink()</b>.</p>
<p>Referenced by <b>_M_unlink()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; constexpr bool <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::_S_constant () [inline], [static], [constexpr]</h3>
<p>Determine if this is a constant iterator.</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_attach()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_attach_single()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; _Iterator &amp; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::base () [inline], [noexcept]</h3>
<p>Return the underlying iterator.</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_Safe_local_iterator()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_is_begin()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_is_end()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::bucket()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator*()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator-&gt;()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; size_type <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::bucket () const [inline]</h3>
<p>Return the bucket.</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_in_same_bucket()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_is_begin()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_is_end()</b>.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::operator _Iterator () const [inline]</h3>
<p>Conversion to underlying non-debug iterator to allow better interaction with non-debug containers.</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; reference <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::operator* () const [inline]</h3>
<p>Iterator dereference.</p>
<p><b>Precondition</b></p>
<p>iterator is dereferenceable</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; _Safe_local_iterator &amp; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::operator++ () [inline]</h3>
<p>Iterator preincrement.</p>
<p><b>Precondition</b></p>
<p>iterator is incrementable</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; _Safe_local_iterator <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::operator++ (int ) [inline]</h3>
<p>Iterator postincrement.</p>
<p><b>Precondition</b></p>
<p>iterator is incrementable</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; pointer <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::operator-&gt; () const [inline]</h3>
<p>Iterator dereference.</p>
<p><b>Precondition</b></p>
<p>iterator is dereferenceable</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; _Safe_local_iterator &amp; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::operator= (_Safe_local_iterator&lt; _Iterator, _Sequence &gt; &amp;&amp; __x) [inline], [noexcept]</h3>
<p>Move assignment.</p>
<p><b>Postcondition</b></p>
<p>__x is singular and unattached</p> <h3>template&lt;typename _Iterator, typename _Sequence&gt; _Safe_local_iterator &amp; <b>__gnu_debug::_Safe_local_iterator</b>&lt; _Iterator, _Sequence &gt;::operator= (const _Safe_local_iterator&lt; _Iterator, _Sequence &gt; &amp; __x) [inline]</h3>
<p>Copy assignment.</p> <h2>Member Data Documentation</h2> <h3><b>_Safe_iterator_base</b>* __gnu_debug::_Safe_iterator_base::_M_next [inherited]</h3>
<p>Pointer to the next iterator in the sequence's list of iterators. Only valid when _M_sequence != NULL.</p>
<p>Referenced by <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>__gnu_debug::_Safe_sequence&lt; _SafeSequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>, and <b>_M_unlink()</b>.</p> <h3><b>_Safe_iterator_base</b>* __gnu_debug::_Safe_iterator_base::_M_prior [inherited]</h3>
<p>Pointer to the previous iterator in the sequence's list of iterators. Only valid when _M_sequence != NULL.</p>
<p>Referenced by <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>__gnu_debug::_Safe_sequence&lt; _SafeSequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>, and <b>_M_unlink()</b>.</p> <h3><b>_Safe_sequence_base</b>* __gnu_debug::_Safe_iterator_base::_M_sequence [inherited]</h3>
<p>The sequence this iterator references; may be NULL to indicate a singular iterator.</p>
<p>Referenced by <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>__gnu_debug::_Safe_local_iterator_base::_Safe_local_iterator_base()</b>, <b>_M_attached_to()</b>, <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>unsigned int __gnu_debug::_Safe_iterator_base::_M_version [inherited]</h3>
<p>The version number of this iterator. The sentinel value 0 is used to indicate an invalidated iterator (i.e., one that is singular because of an operation on the container). This version number must equal the version number in the sequence referenced by _M_sequence for the iterator to be non-singular.</p>
<p>Referenced by <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_M_invalidate()</b>, and <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
