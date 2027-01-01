---
title: "std::__debug::list(3)"
name: "std-__debug-list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__debug-list/"
description: "std::__debug::list< _Tp, _Allocator > – Class std::list with safety/checking/debug instrumentation."
---

<p>std::__debug::list&lt; _Tp, _Allocator &gt; – Class std::list with safety/checking/debug instrumentation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;list&gt;</code></pre><p>Inherits __gnu_debug::_Safe_container&lt; _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware &gt;.</p><p>Inherited by std::__debug::iterator&lt; _Tp, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Allocator allocator_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_const_iterator, list &gt; const_iterator
typedef _Base::const_pointer const_pointer
typedef _Base::const_reference const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef _Base::difference_type difference_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_iterator, list &gt; iterator
typedef _Base::pointer pointer
typedef _Base::reference reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef _Base::size_type size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><pre><code>list (_Base_ref __x)
template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; list (_InputIterator __first, _InputIterator __last, const _Allocator &amp;__a=_Allocator())
list (const _Allocator &amp;__a) noexcept
list (const list &amp;)=default
list (const list &amp;__x, const allocator_type &amp;__a)
list (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a=allocator_type())
list (list &amp;&amp;)=default
list (list &amp;&amp;__x, const allocator_type &amp;__a) noexcept(std::is_nothrow_constructible&lt; _Base, _Base, const allocator_type &amp; &gt;::value)
list (size_type __n, const __type_identity_t&lt; _Tp &gt; &amp;__value, const _Allocator &amp;__a=_Allocator())
list (size_type __n, const allocator_type &amp;__a=allocator_type())
const _Base &amp; _M_base () const noexcept
_Base &amp; _M_base () noexcept
void _M_swap (_Safe_container &amp;__x) noexcept
template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void assign (_InputIterator __first, _InputIterator __last)
void assign (initializer_list&lt; value_type &gt; __l)
void assign (size_type __n, const _Tp &amp;__t)
const_reference back () const noexcept
reference back () noexcept
const_iterator begin () const noexcept
iterator begin () noexcept
const_iterator cbegin () const noexcept
const_iterator cend () const noexcept
void clear () noexcept
const_reverse_iterator crbegin () const noexcept
const_reverse_iterator crend () const noexcept
template&lt;typename... _Args&gt; iterator emplace (const_iterator __position, _Args &amp;&amp;... __args)
const_iterator end () const noexcept
iterator end () noexcept
iterator erase (const_iterator __first, const_iterator __last) noexcept
iterator erase (const_iterator __position) noexcept
const_reference front () const noexcept
reference front () noexcept
iterator insert (const_iterator __p, initializer_list&lt; value_type &gt; __l)
template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert (const_iterator __position, _InputIterator __first, _InputIterator __last)
iterator insert (const_iterator __position, _Tp &amp;&amp;__x)
iterator insert (const_iterator __position, const _Tp &amp;__x)
iterator insert (const_iterator __position, size_type __n, const _Tp &amp;__x)
void merge (list &amp;&amp;__x)
template&lt;class _Compare&gt; void merge (list &amp;&amp;__x, _Compare __comp)
void merge (list &amp;__x)
template&lt;typename _Compare&gt; void merge (list &amp;__x, _Compare __comp)
list &amp; operator= (const list &amp;)=default
list &amp; operator= (initializer_list&lt; value_type &gt; __l)
list &amp; operator= (list &amp;&amp;)=default
void pop_back () noexcept
void pop_front () noexcept
const_reverse_iterator rbegin () const noexcept
reverse_iterator rbegin () noexcept
__remove_return_type remove (const _Tp &amp;__value)
template&lt;class _Predicate&gt; __remove_return_type remove_if (_Predicate __pred)
const_reverse_iterator rend () const noexcept
reverse_iterator rend () noexcept
void resize (size_type __sz)
void resize (size_type __sz, const _Tp &amp;__c)
void sort ()
template&lt;typename _StrictWeakOrdering&gt; void sort (_StrictWeakOrdering __pred)
void splice (const_iterator __position, list &amp;&amp;__x) noexcept
void splice (const_iterator __position, list &amp;&amp;__x, const_iterator __first, const_iterator __last) noexcept
void splice (const_iterator __position, list &amp;&amp;__x, const_iterator __i) noexcept
void splice (const_iterator __position, list &amp;__x) noexcept
void splice (const_iterator __position, list &amp;__x, const_iterator __first, const_iterator __last) noexcept
void splice (const_iterator __position, list &amp;__x, const_iterator __i) noexcept
void swap (list &amp;__x) noexcept(/*conditional */)
__remove_return_type unique ()
template&lt;class _BinaryPredicate&gt; __remove_return_type unique (_BinaryPredicate __binary_pred)</code></pre><h3>Protected Member Functions</h3><p>_Safe_container &amp; _M_safe () noexcept</p><h3>Friends</h3><p>template&lt;typename _ItT, typename _SeqT, typename _CatT&gt; class ::__gnu_debug::_Safe_iterator</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Allocator = std::allocator&lt;_Tp&gt;&gt;</h3>
<p>class std::__debug::list&lt; _Tp, _Allocator &gt;&quot;Class std::list with safety/checking/debug instrumentation.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
