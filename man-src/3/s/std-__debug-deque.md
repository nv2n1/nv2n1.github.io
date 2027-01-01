---
title: "std::__debug::deque(3)"
name: "std-__debug-deque"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__debug-deque/"
description: "std::__debug::deque< _Tp, _Allocator > – Class std::deque with safety/checking/debug instrumentation."
---

<p>std::__debug::deque&lt; _Tp, _Allocator &gt; – Class std::deque with safety/checking/debug instrumentation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;deque&gt;</code></pre><p>Inherits __gnu_debug::_Safe_container&lt; _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware &gt;.</p><h3>Public Types</h3><pre><code>typedef _Allocator allocator_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_const_iterator, deque &gt; const_iterator
typedef _Base::const_pointer const_pointer
typedef _Base::const_reference const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef _Base::difference_type difference_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_iterator, deque &gt; iterator
typedef _Base::pointer pointer
typedef _Base::reference reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef _Base::size_type size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><pre><code>deque (_Base_ref __x)
template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; deque (_InputIterator __first, _InputIterator __last, const _Allocator &amp;__a=_Allocator())
deque (const _Allocator &amp;__a)
deque (const deque &amp;)=default
deque (const deque &amp;__d, const _Allocator &amp;__a)
deque (deque &amp;&amp;)=default
deque (deque &amp;&amp;__d, const _Allocator &amp;__a)
deque (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a=allocator_type())
deque (size_type __n, const __type_identity_t&lt; _Tp &gt; &amp;__value, const _Allocator &amp;__a=_Allocator())
deque (size_type __n, const _Allocator &amp;__a=_Allocator())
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
template&lt;typename... _Args&gt; reference emplace_back (_Args &amp;&amp;... __args)
template&lt;typename... _Args&gt; reference emplace_front (_Args &amp;&amp;... __args)
const_iterator end () const noexcept
iterator end () noexcept
iterator erase (const_iterator __first, const_iterator __last)
iterator erase (const_iterator __position)
const_reference front () const noexcept
reference front () noexcept
template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert (const_iterator __position, _InputIterator __first, _InputIterator __last)
iterator insert (const_iterator __position, _Tp &amp;&amp;__x)
iterator insert (const_iterator __position, const _Tp &amp;__x)
iterator insert (const_iterator __position, initializer_list&lt; value_type &gt; __l)
iterator insert (const_iterator __position, size_type __n, const _Tp &amp;__x)
deque &amp; operator= (const deque &amp;)=default
deque &amp; operator= (deque &amp;&amp;)=default
deque &amp; operator= (initializer_list&lt; value_type &gt; __l)
const_reference operator[] (size_type __n) const noexcept
reference operator[] (size_type __n) noexcept
void pop_back () noexcept
void pop_front () noexcept
void push_back (_Tp &amp;&amp;__x)
void push_back (const _Tp &amp;__x)
void push_front (_Tp &amp;&amp;__x)
void push_front (const _Tp &amp;__x)
const_reverse_iterator rbegin () const noexcept
reverse_iterator rbegin () noexcept
const_reverse_iterator rend () const noexcept
reverse_iterator rend () noexcept
void resize (size_type __sz)
void resize (size_type __sz, const _Tp &amp;__c)
void shrink_to_fit () noexcept
void swap (deque &amp;__x) noexcept(/*conditional */)</code></pre><h3>Protected Member Functions</h3><p>_Safe_container &amp; _M_safe () noexcept</p><h3>Friends</h3><p>template&lt;typename _ItT, typename _SeqT, typename _CatT&gt; class ::__gnu_debug::_Safe_iterator</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Allocator = std::allocator&lt;_Tp&gt;&gt;</h3>
<p>class std::__debug::deque&lt; _Tp, _Allocator &gt;&quot;Class std::deque with safety/checking/debug instrumentation.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
