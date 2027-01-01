---
title: "__gnu_cxx::hash_multiset(3)"
name: "__gnu_cxx-hash_multiset"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-hash_multiset/"
description: "__gnu_cxx::hash_multiset< _Value, _HashFcn, _EqualKey, _Alloc >"
---

<p>__gnu_cxx::hash_multiset&lt; _Value, _HashFcn, _EqualKey, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hash_set&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Ht::allocator_type allocator_type
typedef _Ht::const_iterator const_iterator
typedef _Alloc::const_pointer const_pointer
typedef _Alloc::const_reference const_reference
typedef _Ht::difference_type difference_type
typedef _Ht::hasher hasher
typedef _Ht::const_iterator iterator
typedef _Ht::key_equal key_equal
typedef _Ht::key_type key_type
typedef _Alloc::pointer pointer
typedef _Alloc::reference reference
typedef _Ht::size_type size_type
typedef _Ht::value_type value_type</code></pre><h3>Public Member Functions</h3><pre><code>template&lt;class _InputIterator&gt; hash_multiset (_InputIterator __f, _InputIterator __l)
template&lt;class _InputIterator&gt; hash_multiset (_InputIterator __f, _InputIterator __l, size_type __n)
template&lt;class _InputIterator&gt; hash_multiset (_InputIterator __f, _InputIterator __l, size_type __n, const hasher &amp;__hf)
template&lt;class _InputIterator&gt; hash_multiset (_InputIterator __f, _InputIterator __l, size_type __n, const hasher &amp;__hf, const key_equal &amp;__eql, const allocator_type &amp;__a=allocator_type())
hash_multiset (size_type __n)
hash_multiset (size_type __n, const hasher &amp;__hf)
hash_multiset (size_type __n, const hasher &amp;__hf, const key_equal &amp;__eql, const allocator_type &amp;__a=allocator_type())
iterator begin () const
size_type bucket_count () const
void clear ()
size_type count (const key_type &amp;__key) const
size_type elems_in_bucket (size_type __n) const
bool empty () const
iterator end () const
pair&lt; iterator, iterator &gt; equal_range (const key_type &amp;__key) const
size_type erase (const key_type &amp;__key)
void erase (iterator __f, iterator __l)
void erase (iterator __it)
iterator find (const key_type &amp;__key) const
allocator_type get_allocator () const
hasher hash_funct () const
template&lt;class _InputIterator&gt; void insert (_InputIterator __f, _InputIterator __l)
iterator insert (const value_type &amp;__obj)
iterator insert_noresize (const value_type &amp;__obj)
key_equal key_eq () const
size_type max_bucket_count () const
size_type max_size () const
void resize (size_type __hint)
size_type size () const
void swap (hash_multiset &amp;hs)</code></pre><h3>Friends</h3><pre><code>template&lt;class _Val, class _HF, class _EqK, class _Al&gt; bool operator== (const hash_multiset&lt; _Val, _HF, _EqK, _Al &gt; &amp;, const hash_multiset&lt; _Val, _HF, _EqK, _Al &gt; &amp;)</code></pre><h2>Detailed Description</h2> <h3>template&lt;class _Value, class _HashFcn = hash&lt;_Value&gt;, class _EqualKey = equal_to&lt;_Value&gt;, class _Alloc = allocator&lt;_Value&gt;&gt;</h3>
<p>class __gnu_cxx::hash_multiset&lt; _Value, _HashFcn, _EqualKey, _Alloc &gt;&quot;This is an SGI extension.</p>

<p><b>Todo</b></p>
<p>Needs documentation! See http://gcc.gnu.org/onlinedocs/libstdc++/manual/documentation_style.html</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
