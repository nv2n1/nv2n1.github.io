---
title: "std::__debug::unordered_multimap(3)"
name: "std-__debug-unordered_multimap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-__debug-unordered_multimap/"
description: "std::__debug::unordered_multimap< _Key, _Tp, _Hash, _Pred, _Alloc > – Class std::unordered_multimap with safety/checking/debug instrumentation."
---

<p>std::__debug::unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; – Class std::unordered_multimap with safety/checking/debug instrumentation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unordered_map&gt;</code></pre><p>Inherits __gnu_debug::_Safe_container&lt; _SafeContainer, _Alloc, _SafeBase, _IsCxx11AllocatorAware &gt;.</p><h3>Public Types</h3><pre><code>typedef _Base::allocator_type allocator_type
typedef __gnu_debug::_Safe_iterator&lt; _Base_const_iterator, unordered_multimap &gt; const_iterator
typedef __gnu_debug::_Safe_local_iterator&lt; _Base_const_local_iterator, unordered_multimap &gt; const_local_iterator
typedef _Base::hasher hasher
typedef __gnu_debug::_Safe_iterator&lt; _Base_iterator, unordered_multimap &gt; iterator
typedef _Base::key_equal key_equal
typedef _Base::key_type key_type
typedef __gnu_debug::_Safe_local_iterator&lt; _Base_local_iterator, unordered_multimap &gt; local_iterator
using node_type
typedef _Base::size_type size_type
typedef _Base::value_type value_type</code></pre><h3>Public Member Functions</h3><pre><code>unordered_multimap (_Base_ref __x)
template&lt;typename _InputIterator&gt; unordered_multimap (_InputIterator __first, _InputIterator __last, size_type __n, const allocator_type &amp;__a)
template&lt;typename _InputIterator&gt; unordered_multimap (_InputIterator __first, _InputIterator __last, size_type __n, const hasher &amp;__hf, const allocator_type &amp;__a)
template&lt;typename _InputIterator&gt; unordered_multimap (_InputIterator __first, _InputIterator __last, size_type __n=0, const hasher &amp;__hf=hasher(), const key_equal &amp;__eql=key_equal(), const allocator_type &amp;__a=allocator_type())
unordered_multimap (const allocator_type &amp;__a)
unordered_multimap (const unordered_multimap &amp;)=default
unordered_multimap (const unordered_multimap &amp;__umap, const allocator_type &amp;__a)
unordered_multimap (initializer_list&lt; value_type &gt; __l, size_type __n, const allocator_type &amp;__a)
unordered_multimap (initializer_list&lt; value_type &gt; __l, size_type __n, const hasher &amp;__hf, const allocator_type &amp;__a)
unordered_multimap (initializer_list&lt; value_type &gt; __l, size_type __n=0, const hasher &amp;__hf=hasher(), const key_equal &amp;__eql=key_equal(), const allocator_type &amp;__a=allocator_type())
unordered_multimap (size_type __n, const allocator_type &amp;__a)
unordered_multimap (size_type __n, const hasher &amp;__hf, const allocator_type &amp;__a)
unordered_multimap (size_type __n, const hasher &amp;__hf=hasher(), const key_equal &amp;__eql=key_equal(), const allocator_type &amp;__a=allocator_type())
unordered_multimap (unordered_multimap &amp;&amp;)=default
unordered_multimap (unordered_multimap &amp;&amp;__umap, const allocator_type &amp;__a) noexcept(noexcept(_Base(std::move(__umap._M_base()), __a)))
const _Base &amp; _M_base () const noexcept
_Base &amp; _M_base () noexcept
void _M_swap (_Safe_container &amp;__x) noexcept
const_iterator begin () const noexcept
iterator begin () noexcept
local_iterator begin (size_type __b)
const_local_iterator begin (size_type __b) const
size_type bucket_size (size_type __b) const
const_iterator cbegin () const noexcept
const_local_iterator cbegin (size_type __b) const
const_iterator cend () const noexcept
const_local_iterator cend (size_type __b) const
void clear () noexcept
template&lt;typename... _Args&gt; iterator emplace (_Args &amp;&amp;... __args)
template&lt;typename... _Args&gt; iterator emplace_hint (const_iterator __hint, _Args &amp;&amp;... __args)
const_iterator end () const noexcept
iterator end () noexcept
local_iterator end (size_type __b)
const_local_iterator end (size_type __b) const
std::pair&lt; iterator, iterator &gt; equal_range (const key_type &amp;__key)
std::pair&lt; const_iterator, const_iterator &gt; equal_range (const key_type &amp;__key) const
size_type erase (const key_type &amp;__key)
iterator erase (const_iterator __first, const_iterator __last)
iterator erase (const_iterator __it)
iterator erase (iterator __it)
node_type extract (const key_type &amp;__key)
node_type extract (const_iterator __position)
iterator find (const key_type &amp;__key)
const_iterator find (const key_type &amp;__key) const
template&lt;typename _InputIterator&gt; void insert (_InputIterator __first, _InputIterator __last)
template&lt;typename _Pair, typename = typename std::enable_if&lt;std::is_constructible&lt;value_type, _Pair&amp;&amp;&gt;::value&gt;::type&gt; iterator insert (_Pair &amp;&amp;__obj)
iterator insert (const value_type &amp;__obj)
template&lt;typename _Pair, typename = typename std::enable_if&lt;std::is_constructible&lt;value_type, _Pair&amp;&amp;&gt;::value&gt;::type&gt; iterator insert (const_iterator __hint, _Pair &amp;&amp;__obj)
iterator insert (const_iterator __hint, const value_type &amp;__obj)
iterator insert (const_iterator __hint, node_type &amp;&amp;__nh)
iterator insert (const_iterator __hint, value_type &amp;&amp;__x)
iterator insert (node_type &amp;&amp;__nh)
void insert (std::initializer_list&lt; value_type &gt; __l)
iterator insert (value_type &amp;&amp;__x)
float max_load_factor () const noexcept
void max_load_factor (float __f)
unordered_multimap &amp; operator= (const unordered_multimap &amp;)=default
unordered_multimap &amp; operator= (initializer_list&lt; value_type &gt; __l)
unordered_multimap &amp; operator= (unordered_multimap &amp;&amp;)=default
void swap (unordered_multimap &amp;__x) noexcept(noexcept(declval&lt; _Base &amp; &gt;().swap(__x)))</code></pre><h3>Protected Member Functions</h3><p>_Safe_container &amp; _M_safe () noexcept</p><h3>Friends</h3><p>template&lt;typename _ItT, typename _SeqT, typename _CatT&gt; class ::__gnu_debug::_Safe_iterator template&lt;typename _ItT, typename _SeqT&gt; class ::__gnu_debug::_Safe_local_iterator</p><h2>Detailed Description</h2> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = std::hash&lt;_Key&gt;, typename _Pred = std::equal_to&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt;</h3>
<p>class std::__debug::unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;&quot;Class std::unordered_multimap with safety/checking/debug instrumentation.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
