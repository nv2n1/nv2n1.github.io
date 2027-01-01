---
title: "std::__debug::forward_list(3)"
name: "std-__debug-forward_list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__debug-forward_list/"
description: "std::__debug::forward_list< _Tp, _Alloc > – Class std::forward_list with safety/checking/debug instrumentation."
---

<p>std::__debug::forward_list&lt; _Tp, _Alloc &gt; – Class std::forward_list with safety/checking/debug instrumentation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;forward_list&gt;</code></pre><p>Inherits __gnu_debug::_Safe_container&lt; _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware &gt;.</p><p>Inherited by std::__debug::forward_list&lt; _Tp, _Alloc &gt;, and std::__debug::iterator&lt; _Tp, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Base::allocator_type allocator_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_const_iterator, forward_list &gt; const_iterator
typedef _Base::const_pointer const_pointer
typedef _Base::const_reference const_reference
typedef _Base::difference_type difference_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_iterator, forward_list &gt; iterator
typedef _Base::pointer pointer
typedef _Base::reference reference
typedef _Base::size_type size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><pre><code>forward_list (_Base_ref __x)
template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; forward_list (_InputIterator __first, _InputIterator __last, const allocator_type &amp;__al=allocator_type())
forward_list (const allocator_type &amp;__al) noexcept
forward_list (const forward_list &amp;)=default
forward_list (const forward_list &amp;__list, const allocator_type &amp;__al)
forward_list (forward_list &amp;&amp;)=default
forward_list (forward_list &amp;&amp;__list, const allocator_type &amp;__al) noexcept(std::is_nothrow_constructible&lt; _Base, _Base, const allocator_type &amp; &gt;::value)
forward_list (size_type __n, const __type_identity_t&lt; _Tp &gt; &amp;__value, const allocator_type &amp;__al=allocator_type())
forward_list (size_type __n, const allocator_type &amp;__al=allocator_type())
forward_list (std::initializer_list&lt; _Tp &gt; __il, const allocator_type &amp;__al=allocator_type())
const _Base &amp; _M_base () const noexcept
_Base &amp; _M_base () noexcept
void _M_swap (_Safe_container &amp;__x) noexcept
template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void assign (_InputIterator __first, _InputIterator __last)
void assign (size_type __n, const _Tp &amp;__val)
void assign (std::initializer_list&lt; _Tp &gt; __il)
const_iterator before_begin () const noexcept
iterator before_begin () noexcept
const_iterator begin () const noexcept
iterator begin () noexcept
const_iterator cbefore_begin () const noexcept
const_iterator cbegin () const noexcept
const_iterator cend () const noexcept
void clear () noexcept
template&lt;typename... _Args&gt; iterator emplace_after (const_iterator __pos, _Args &amp;&amp;... __args)
const_iterator end () const noexcept
iterator end () noexcept
iterator erase_after (const_iterator __pos)
iterator erase_after (const_iterator __pos, const_iterator __last)
reference front ()
const_reference front () const
template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert_after (const_iterator __pos, _InputIterator __first, _InputIterator __last)
iterator insert_after (const_iterator __pos, _Tp &amp;&amp;__val)
iterator insert_after (const_iterator __pos, const _Tp &amp;__val)
iterator insert_after (const_iterator __pos, size_type __n, const _Tp &amp;__val)
iterator insert_after (const_iterator __pos, std::initializer_list&lt; _Tp &gt; __il)
void merge (forward_list &amp;&amp;__list)
template&lt;typename _Comp&gt; void merge (forward_list &amp;&amp;__list, _Comp __comp)
void merge (forward_list &amp;__list)
template&lt;typename _Comp&gt; void merge (forward_list &amp;__list, _Comp __comp)
forward_list &amp; operator= (const forward_list &amp;)=default
forward_list &amp; operator= (forward_list &amp;&amp;)=default
forward_list &amp; operator= (std::initializer_list&lt; _Tp &gt; __il)
void pop_front ()
__remove_return_type remove (const _Tp &amp;__val)
template&lt;typename _Pred&gt; __remove_return_type remove_if (_Pred __pred)
void resize (size_type __sz)
void resize (size_type __sz, const value_type &amp;__val)
void splice_after (const_iterator __pos, forward_list &amp;&amp;__list)
void splice_after (const_iterator __pos, forward_list &amp;&amp;__list, const_iterator __before, const_iterator __last)
void splice_after (const_iterator __pos, forward_list &amp;&amp;__list, const_iterator __i)
void splice_after (const_iterator __pos, forward_list &amp;__list)
void splice_after (const_iterator __pos, forward_list &amp;__list, const_iterator __before, const_iterator __last)
void splice_after (const_iterator __pos, forward_list &amp;__list, const_iterator __i)
void swap (forward_list &amp;__list) noexcept(noexcept(declval&lt; _Base &amp; &gt;().swap(__list)))
__remove_return_type unique ()
template&lt;typename _BinPred&gt; __remove_return_type unique (_BinPred __binary_pred)</code></pre><h3>Protected Member Functions</h3><p>_Safe_container &amp; _M_safe () noexcept</p><h3>Friends</h3><p>template&lt;typename _ItT, typename _SeqT, typename _CatT&gt; class ::__gnu_debug::_Safe_iterator</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt;</h3>
<p>class std::__debug::forward_list&lt; _Tp, _Alloc &gt;&quot;Class std::forward_list with safety/checking/debug instrumentation.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
