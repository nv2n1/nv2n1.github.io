---
title: "__gnu_debug::_Safe_local_iterator_base(3)"
name: "__gnu_debug-_safe_local_iterator_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_debug-_safe_local_iterator_base/"
description: "__gnu_debug::_Safe_local_iterator_base – Basic functionality for a safe iterator."
---

<p>__gnu_debug::_Safe_local_iterator_base – Basic functionality for a <i>safe</i> iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;safe_unordered_base.h&gt;</code></pre><p>Inherits __gnu_debug::_Safe_iterator_base.</p><p>Inherited by __gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;, __gnu_debug::_Safe_local_iterator&lt; _Base_local_iterator, unordered_map &gt;, __gnu_debug::_Safe_local_iterator&lt; _Base_const_local_iterator, unordered_map &gt;, __gnu_debug::_Safe_local_iterator&lt; _Base_local_iterator, unordered_multimap &gt;, __gnu_debug::_Safe_local_iterator&lt; _Base_const_local_iterator, unordered_multimap &gt;, __gnu_debug::_Safe_local_iterator&lt; _Base_local_iterator, unordered_set &gt;, __gnu_debug::_Safe_local_iterator&lt; _Base_const_local_iterator, unordered_set &gt;, __gnu_debug::_Safe_local_iterator&lt; _Base_local_iterator, unordered_multiset &gt;, __gnu_debug::_Safe_local_iterator&lt; _Base_const_local_iterator, unordered_multiset &gt;, and __gnu_debug::_Safe_local_iterator&lt; _Iterator, _Sequence &gt;.</p><h3>Public Member Functions</h3><pre><code>bool _M_attached_to (const _Safe_sequence_base *__seq) const
bool _M_can_compare (const _Safe_iterator_base &amp;__x) const throw ()
void _M_invalidate ()
void _M_reset () throw ()
bool _M_singular () const throw ()
void _M_unlink () throw ()</code></pre><h3>Public Attributes</h3><p>_Safe_iterator_base * _M_next _Safe_iterator_base * _M_prior _Safe_sequence_base * _M_sequence unsigned int _M_version</p><h3>Protected Member Functions</h3><pre><code>_Safe_local_iterator_base ()
_Safe_local_iterator_base (const _Safe_local_iterator_base &amp;__x, bool __constant)
_Safe_local_iterator_base (const _Safe_sequence_base *__seq, bool __constant)
void _M_attach (_Safe_sequence_base *__seq, bool __constant)
void _M_attach_single (_Safe_sequence_base *__seq, bool __constant) throw ()
void _M_detach ()
void _M_detach_single () throw ()
_Safe_unordered_container_base * _M_get_container () const noexcept
__gnu_cxx::__mutex &amp; _M_get_mutex () throw ()</code></pre><h2>Detailed Description</h2>
<p>Basic functionality for a <i>safe</i> iterator.</p>
<p>The _Safe_local_iterator_base base class implements the functionality of a safe local iterator that is not specific to a particular iterator type. It contains a pointer back to the container it references along with iterator version information and pointers to form a doubly-linked list of local iterators referenced by the container.</p>

<p>This class must not perform any operations that can throw an exception, or the exception guarantees of derived iterators will be broken.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_debug::_Safe_local_iterator_base::_Safe_local_iterator_base () [inline], [protected]</h3>
<p>Initializes the iterator and makes it singular.</p>
<p>Referenced by <b>_Safe_local_iterator_base()</b>.</p> <h3>__gnu_debug::_Safe_local_iterator_base::_Safe_local_iterator_base (const _Safe_sequence_base * __seq, bool __constant) [inline], [protected]</h3>
<p>Initialize the iterator to reference the container pointed to by __seq. __constant is true when we are initializing a constant local iterator, and false if it is a mutable local iterator. Note that __seq may be NULL, in which case the iterator will be singular. Otherwise, the iterator will reference __seq and be nonsingular.</p>
<p>References <b>_M_attach()</b>.</p> <h3>__gnu_debug::_Safe_local_iterator_base::_Safe_local_iterator_base (const _Safe_local_iterator_base &amp; __x, bool __constant) [inline], [protected]</h3>
<p>Initializes the iterator to reference the same container that __x does. __constant is true if this is a constant iterator, and false if it is mutable.</p>
<p>References <b>_Safe_local_iterator_base()</b>, <b>_M_attach()</b>, and <b>__gnu_debug::_Safe_iterator_base::_M_sequence</b>.</p> <h2>Member Function Documentation</h2> <h3>void __gnu_debug::_Safe_local_iterator_base::_M_attach (_Safe_sequence_base * __seq, bool __constant) [protected]</h3>
<p>Attaches this iterator to the given container, detaching it from whatever container it was attached to originally. If the new container is the NULL pointer, the iterator is left unattached.</p>
<p>References <b>_M_attach()</b>.</p>
<p>Referenced by <b>_Safe_local_iterator_base()</b>, <b>_Safe_local_iterator_base()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_attach()</b>, and <b>_M_attach()</b>.</p> <h3>void __gnu_debug::_Safe_local_iterator_base::_M_attach_single (_Safe_sequence_base * __seq, bool __constant) [protected]</h3>
<p>Likewise, but not thread-safe.</p>
<p>References <b>_M_attach_single()</b>.</p>
<p>Referenced by <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_attach_single()</b>, and <b>_M_attach_single()</b>.</p> <h3>bool __gnu_debug::_Safe_iterator_base::_M_attached_to (const _Safe_sequence_base * __seq) const [inline], [inherited]</h3>
<p>Determines if we are attached to the given sequence.</p>
<p>References <b>_M_attached_to()</b>, and <b>_M_sequence</b>.</p>
<p>Referenced by <b>_M_attached_to()</b>.</p> <h3>bool __gnu_debug::_Safe_iterator_base::_M_can_compare (const <b>_Safe_iterator_base</b> &amp; __x) const [inherited]</h3>
<p>Can we compare this iterator to the given iterator __x? Returns true if both iterators are nonsingular and reference the same sequence.</p>
<p>References <b>_Safe_iterator_base()</b>, and <b>_M_can_compare()</b>.</p>
<p>Referenced by <b>_M_can_compare()</b>.</p> <h3>void __gnu_debug::_Safe_local_iterator_base::_M_detach () [protected]</h3>
<p>Detach the iterator for whatever container it is attached to, if any.</p>
<p>References <b>_M_detach()</b>.</p>
<p>Referenced by <b>_M_detach()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>void __gnu_debug::_Safe_local_iterator_base::_M_detach_single () [protected]</h3>
<p>Likewise, but not thread-safe.</p>
<p>References <b>_M_detach_single()</b>.</p>
<p>Referenced by <b>_M_detach_single()</b>.</p> <h3>__gnu_cxx::__mutex &amp; __gnu_debug::_Safe_iterator_base::_M_get_mutex () [protected], [inherited]</h3>
<p>For use in _Safe_iterator.</p>
<p>Referenced by <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::operator++()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::operator++()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator++()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::operator=()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::operator=()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>void __gnu_debug::_Safe_iterator_base::_M_invalidate () [inline], [inherited]</h3>
<p>Invalidate the iterator, making it singular.</p>
<p>References <b>_M_invalidate()</b>, and <b>_M_version</b>.</p>
<p>Referenced by <b>_M_invalidate()</b>.</p> <h3>void __gnu_debug::_Safe_iterator_base::_M_reset () [inherited]</h3>
<p>Reset all member variables</p> <h3>bool __gnu_debug::_Safe_iterator_base::_M_singular () const [inherited]</h3>
<p>Is this iterator singular?</p>
<p>Referenced by <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::_Safe_iterator()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_Safe_local_iterator()</b>, <b>__gnu_debug::__check_singular_aux()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::_M_dereferenceable()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_dereferenceable()</b>, <b>__gnu_debug::_Safe_iterator&lt; _Base_iterator, map &gt;::_M_incrementable()</b>, <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::_M_incrementable()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>void __gnu_debug::_Safe_iterator_base::_M_unlink () [inline], [inherited]</h3>
<p>Unlink itself</p>
<p>References <b>_M_next</b>, <b>_M_prior</b>, and <b>_M_unlink()</b>.</p>
<p>Referenced by <b>_M_unlink()</b>.</p> <h2>Member Data Documentation</h2> <h3><b>_Safe_iterator_base</b>* __gnu_debug::_Safe_iterator_base::_M_next [inherited]</h3>
<p>Pointer to the next iterator in the sequence's list of iterators. Only valid when _M_sequence != NULL.</p>
<p>Referenced by <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>__gnu_debug::_Safe_sequence&lt; _SafeSequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>, and <b>_M_unlink()</b>.</p> <h3><b>_Safe_iterator_base</b>* __gnu_debug::_Safe_iterator_base::_M_prior [inherited]</h3>
<p>Pointer to the previous iterator in the sequence's list of iterators. Only valid when _M_sequence != NULL.</p>
<p>Referenced by <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>__gnu_debug::_Safe_sequence&lt; _SafeSequence &gt;::_M_invalidate_if()</b>, <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>, and <b>_M_unlink()</b>.</p> <h3>_Safe_sequence_base* __gnu_debug::_Safe_iterator_base::_M_sequence [inherited]</h3>
<p>The sequence this iterator references; may be NULL to indicate a singular iterator.</p>
<p>Referenced by <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>__gnu_debug::_Safe_local_iterator_base::_Safe_local_iterator_base()</b>, <b>_M_attached_to()</b>, <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>, and <b>__gnu_debug::_Safe_local_iterator&lt; _OtherIterator, _Sequence &gt;::operator=()</b>.</p> <h3>unsigned int __gnu_debug::_Safe_iterator_base::_M_version [inherited]</h3>
<p>The version number of this iterator. The sentinel value 0 is used to indicate an invalidated iterator (i.e., one that is singular because of an operation on the container). This version number must equal the version number in the sequence referenced by _M_sequence for the iterator to be non-singular.</p>
<p>Referenced by <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_Safe_iterator_base()</b>, <b>_M_invalidate()</b>, and <b>__gnu_debug::_Safe_sequence&lt; _Sequence &gt;::_M_transfer_from_if()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
