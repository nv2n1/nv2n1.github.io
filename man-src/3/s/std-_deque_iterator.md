---
title: "std::_Deque_iterator(3)"
name: "std-_deque_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_deque_iterator/"
description: "std::_Deque_iterator< _Tp, _Ref, _Ptr > – A deque::iterator."
---

<p>std::_Deque_iterator&lt; _Tp, _Ref, _Ptr &gt; – A deque::iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_deque.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef __ptr_rebind&lt; _Ptr, _Tp &gt; _Elt_pointer
typedef __ptr_rebind&lt; _Ptr, _Elt_pointer &gt; _Map_pointer
typedef _Deque_iterator _Self
typedef __iter&lt; const _Tp &gt; const_iterator
typedef ptrdiff_t difference_type
typedef __iter&lt; _Tp &gt; iterator
typedef std::random_access_iterator_tag iterator_category
typedef _Ptr pointer
typedef _Ref reference
typedef size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>_Deque_iterator (_Elt_pointer __x, _Map_pointer __y) noexcept _Deque_iterator (const _Deque_iterator &amp;__x) noexcept template&lt;typename _Iter, typename = _Require&lt;is_same&lt;_Self, const_iterator&gt;, is_same&lt;_Iter, iterator&gt;&gt;&gt; _Deque_iterator (const _Iter &amp;__x) noexcept iterator _M_const_cast () const noexcept void _M_set_node (_Map_pointer __new_node) noexcept reference operator* () const noexcept _Self &amp; operator++ () noexcept _Self operator++ (int) noexcept _Self &amp; operator+= (difference_type __n) noexcept _Self &amp; operator-- () noexcept _Self operator-- (int) noexcept _Self &amp; operator-= (difference_type __n) noexcept pointer operator-&gt; () const noexcept _Deque_iterator &amp; operator= (const _Deque_iterator &amp;)=default reference operator[] (difference_type __n) const noexcept</p><h3>Static Public Member Functions</h3><p>static size_t _S_buffer_size () noexcept</p><h3>Public Attributes</h3><p>_Elt_pointer _M_cur _Elt_pointer _M_first _Elt_pointer _M_last _Map_pointer _M_node</p><h3>Friends</h3><p>template&lt;typename _RefR, typename _PtrR&gt; bool operator!= (const _Self &amp;__x, const _Deque_iterator&lt; _Tp, _RefR, _PtrR &gt; &amp;__y) noexcept bool operator!= (const _Self &amp;__x, const _Self &amp;__y) noexcept _Self operator+ (const _Self &amp;__x, difference_type __n) noexcept _Self operator+ (difference_type __n, const _Self &amp;__x) noexcept template&lt;typename _RefR, typename _PtrR&gt; difference_type operator- (const _Self &amp;__x, const _Deque_iterator&lt; _Tp, _RefR, _PtrR &gt; &amp;__y) noexcept difference_type operator- (const _Self &amp;__x, const _Self &amp;__y) noexcept _Self operator- (const _Self &amp;__x, difference_type __n) noexcept template&lt;typename _RefR, typename _PtrR&gt; bool operator&lt; (const _Self &amp;__x, const _Deque_iterator&lt; _Tp, _RefR, _PtrR &gt; &amp;__y) noexcept bool operator&lt; (const _Self &amp;__x, const _Self &amp;__y) noexcept template&lt;typename _RefR, typename _PtrR&gt; bool operator&lt;= (const _Self &amp;__x, const _Deque_iterator&lt; _Tp, _RefR, _PtrR &gt; &amp;__y) noexcept bool operator&lt;= (const _Self &amp;__x, const _Self &amp;__y) noexcept template&lt;typename _RefR, typename _PtrR&gt; bool operator== (const _Self &amp;__x, const _Deque_iterator&lt; _Tp, _RefR, _PtrR &gt; &amp;__y) noexcept bool operator== (const _Self &amp;__x, const _Self &amp;__y) noexcept template&lt;typename _RefR, typename _PtrR&gt; bool operator&gt; (const _Self &amp;__x, const _Deque_iterator&lt; _Tp, _RefR, _PtrR &gt; &amp;__y) noexcept bool operator&gt; (const _Self &amp;__x, const _Self &amp;__y) noexcept template&lt;typename _RefR, typename _PtrR&gt; bool operator&gt;= (const _Self &amp;__x, const _Deque_iterator&lt; _Tp, _RefR, _PtrR &gt; &amp;__y) noexcept bool operator&gt;= (const _Self &amp;__x, const _Self &amp;__y) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Ref, typename _Ptr&gt;</h3>
<p>struct std::_Deque_iterator&lt; _Tp, _Ref, _Ptr &gt;&quot;A deque::iterator.</p>
<p>Quite a bit of intelligence here. Much of the functionality of deque is actually passed off to this class. A deque holds two of these internally, marking its valid range. Access to elements is done as offsets of either of those two, relying on operator overloading in this class.</p>

<p>All the functions are op overloads except for _M_set_node.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Ref, typename _Ptr&gt; void <b>std::_Deque_iterator</b>&lt; _Tp, _Ref, _Ptr &gt;::_M_set_node (_Map_pointer __new_node) [inline], [noexcept]</h3>
<p>Prepares to traverse new_node. Sets everything except _M_cur, which should therefore be set by the caller immediately afterwards, based on _M_first and _M_last.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
