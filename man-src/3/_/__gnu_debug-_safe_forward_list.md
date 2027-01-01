---
title: "__gnu_debug::_Safe_forward_list(3)"
name: "__gnu_debug-_safe_forward_list"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_debug-_safe_forward_list/"
description: "__gnu_debug::_Safe_forward_list< _SafeSequence > – Special iterators swap and invalidation for forward_list because of the before_begin iterator."
---

<p>__gnu_debug::_Safe_forward_list&lt; _SafeSequence &gt; – Special iterators swap and invalidation for forward_list because of the before_begin iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;forward_list&gt;</code></pre><p>Inherits __gnu_debug::_Safe_sequence&lt; _SafeSequence &gt;.</p><p>Inherited by __gnu_debug::_Safe_container&lt; forward_list, _Alloc, __gnu_debug::_Safe_forward_list &gt;.</p><h3>Public Member Functions</h3><pre><code>void _M_invalidate_if (_Predicate __pred)
void _M_transfer_from_if (_Safe_sequence &amp;__from, _Predicate __pred)</code></pre><h3>Public Attributes</h3><p>_Safe_iterator_base * _M_const_iterators The list of constant iterators that reference this container. _Safe_iterator_base * _M_iterators The list of mutable iterators that reference this container. unsigned int _M_version The container version number. This number may never be 0.</p><h3>Protected Member Functions</h3><p>void _M_detach_all () void _M_detach_singular () __gnu_cxx::__mutex &amp; _M_get_mutex () throw () void _M_invalidate_all () void _M_invalidate_all () const void _M_revalidate_singular () void _M_swap (_Safe_sequence_base &amp;) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _SafeSequence&gt;</h3>
<p>class __gnu_debug::_Safe_forward_list&lt; _SafeSequence &gt;&quot;Special iterators swap and invalidation for forward_list because of the before_begin iterator.</p> <h2>Member Function Documentation</h2> <h3>void <b>__gnu_debug::_Safe_sequence_base::_M_detach_all</b> () [protected], [inherited]</h3>
<p>Detach all iterators, leaving them singular.</p> <h3>void <b>__gnu_debug::_Safe_sequence_base::_M_detach_singular</b> () [protected], [inherited]</h3>
<p>Detach all singular iterators.</p>
<p><b>Postcondition</b></p>
<p>for all iterators i attached to this sequence, i-&gt;_M_version == _M_version.</p> <h3>__gnu_cxx::__mutex &amp; <b>__gnu_debug::_Safe_sequence_base::_M_get_mutex</b> () [protected], [inherited]</h3>
<p>For use in _Safe_sequence.</p> <h3>void <b>__gnu_debug::_Safe_sequence_base::_M_invalidate_all</b> () const [inline], [protected], [inherited]</h3>
<p>Invalidates all iterators.</p> <h3>void <b>__gnu_debug::_Safe_sequence</b>&lt; _SafeSequence &gt;::_M_invalidate_if (_Predicate __pred) [inherited]</h3>
<p>Invalidates all iterators x that reference this sequence, are not singular, and for which __pred(x) returns true. __pred will be invoked with the normal iterators nested in the safe ones.</p>
<p>References <b>__gnu_debug::_Safe_iterator_base::_M_next</b>, and <b>__gnu_debug::_Safe_iterator_base::_M_prior</b>.</p> <h3>void <b>__gnu_debug::_Safe_sequence_base::_M_revalidate_singular</b> () [protected], [inherited]</h3>
<p>Revalidates all attached singular iterators. This method may be used to validate iterators that were invalidated before (but for some reason, such as an exception, need to become valid again).</p> <h3>void <b>__gnu_debug::_Safe_sequence</b>&lt; _SafeSequence &gt;::_M_transfer_from_if (<b>_Safe_sequence</b>&lt; _SafeSequence &gt; &amp; __from, _Predicate __pred) [inherited]</h3>
<p>Transfers all iterators x that reference from sequence, are not singular, and for which __pred(x) returns true. __pred will be invoked with the normal iterators nested in the safe ones.</p> <h2>Member Data Documentation</h2> <h3><b>_Safe_iterator_base</b>* <b>__gnu_debug::_Safe_sequence_base::_M_const_iterators</b> [inherited]</h3>
<p>The list of constant iterators that reference this container.</p> <h3><b>_Safe_iterator_base</b>* <b>__gnu_debug::_Safe_sequence_base::_M_iterators</b> [inherited]</h3>
<p>The list of mutable iterators that reference this container.</p> <h3>unsigned int <b>__gnu_debug::_Safe_sequence_base::_M_version</b> [mutable], [inherited]</h3>
<p>The container version number. This number may never be 0.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
