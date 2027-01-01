---
title: "std::__debug::vector(3)"
name: "std-__debug-vector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__debug-vector/"
description: "std::__debug::vector< _Tp, _Allocator > – Class std::vector with safety/checking/debug instrumentation."
---

<p>std::__debug::vector&lt; _Tp, _Allocator &gt; – Class std::vector with safety/checking/debug instrumentation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vector&gt;</code></pre><p>Inherits __gnu_debug::_Safe_container&lt; _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware &gt;, and .</p><p>Inherited by std::__debug::vector&lt; _Tp, std::allocator&lt; _Tp &gt; &gt;.</p><h3>Public Types</h3><pre><code>typedef _Allocator allocator_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_const_iterator, vector &gt; const_iterator
typedef _Base::const_pointer const_pointer
typedef _Base::const_reference const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef _Base::difference_type difference_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_iterator, vector &gt; iterator
typedef _Base::pointer pointer
typedef _Base::reference reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef _Base::size_type size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><pre><code>vector (_Base_ref __x)
Construction from a normal-mode vector. template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; vector (_InputIterator __first, _InputIterator __last, const _Allocator &amp;__a=_Allocator())
vector (const _Allocator &amp;__a) noexcept
vector (const vector &amp;)=default
vector (const vector &amp;__x, const allocator_type &amp;__a)
vector (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a=allocator_type())
vector (size_type __n, const __type_identity_t&lt; _Tp &gt; &amp;__value, const _Allocator &amp;__a=_Allocator())
vector (size_type __n, const _Allocator &amp;__a=_Allocator())
vector (vector &amp;&amp;)=default
vector (vector &amp;&amp;__x, const allocator_type &amp;__a) noexcept(std::is_nothrow_constructible&lt; _Base, _Base, const allocator_type &amp; &gt;::value)
const _Base &amp; _M_base () const noexcept
_Base &amp; _M_base () noexcept
void _M_swap (_Safe_container &amp;__x) noexcept
template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void assign (_InputIterator __first, _InputIterator __last)
void assign (initializer_list&lt; value_type &gt; __l)
void assign (size_type __n, const _Tp &amp;__u)
const_reference back () const noexcept
reference back () noexcept
const_iterator begin () const noexcept
iterator begin () noexcept
size_type capacity () const noexcept
const_iterator cbegin () const noexcept
const_iterator cend () const noexcept
void clear () noexcept
const_reverse_iterator crbegin () const noexcept
const_reverse_iterator crend () const noexcept
template&lt;typename... _Args&gt; iterator emplace (const_iterator __position, _Args &amp;&amp;... __args)
template&lt;typename... _Args&gt; reference emplace_back (_Args &amp;&amp;... __args)
const_iterator end () const noexcept
iterator end () noexcept
iterator erase (const_iterator __first, const_iterator __last)
iterator erase (const_iterator __position)
const_reference front () const noexcept
reference front () noexcept
template&lt;class _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert (const_iterator __position, _InputIterator __first, _InputIterator __last)
template&lt;typename _Up = _Tp&gt; __gnu_cxx::__enable_if&lt;!std::__are_same&lt; _Up, bool &gt;::__value, iterator &gt;::__type insert (const_iterator __position, _Tp &amp;&amp;__x)
iterator insert (const_iterator __position, const _Tp &amp;__x)
iterator insert (const_iterator __position, initializer_list&lt; value_type &gt; __l)
iterator insert (const_iterator __position, size_type __n, const _Tp &amp;__x)
vector &amp; operator= (const vector &amp;)=default
vector &amp; operator= (initializer_list&lt; value_type &gt; __l)
vector &amp; operator= (vector &amp;&amp;)=default
const_reference operator[] (size_type __n) const noexcept
reference operator[] (size_type __n) noexcept
void pop_back () noexcept
template&lt;typename _Up = _Tp&gt; __gnu_cxx::__enable_if&lt;!std::__are_same&lt; _Up, bool &gt;::__value, void &gt;::__type push_back (_Tp &amp;&amp;__x)
void push_back (const _Tp &amp;__x)
const_reverse_iterator rbegin () const noexcept
reverse_iterator rbegin () noexcept
const_reverse_iterator rend () const noexcept
reverse_iterator rend () noexcept
void reserve (size_type __n)
void resize (size_type __sz)
void resize (size_type __sz, const _Tp &amp;__c)
void shrink_to_fit ()
void swap (vector &amp;__x) noexcept(/*conditional */)</code></pre><h3>Protected Member Functions</h3><p>bool _M_requires_reallocation (size_type __elements) const noexcept _Safe_container &amp; _M_safe () noexcept void _M_update_guaranteed_capacity () noexcept</p><h3>Protected Attributes</h3><p>size_type _M_guaranteed_capacity</p><h3>Friends</h3><p>template&lt;typename _ItT, typename _SeqT, typename _CatT&gt; class ::__gnu_debug::_Safe_iterator</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Allocator = std::allocator&lt;_Tp&gt;&gt;</h3>
<p>class std::__debug::vector&lt; _Tp, _Allocator &gt;&quot;Class std::vector with safety/checking/debug instrumentation.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _Allocator = std::allocator&lt;_Tp&gt;&gt; <b>std::__debug::vector</b>&lt; _Tp, _Allocator &gt;::vector (_Base_ref __x) [inline]</h3>
<p>Construction from a normal-mode vector.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
