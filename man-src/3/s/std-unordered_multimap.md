---
title: "std::unordered_multimap(3)"
name: "std-unordered_multimap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-unordered_multimap/"
description: "std::unordered_multimap< _Key, _Tp, _Hash, _Pred, _Alloc > – A standard container composed of equivalent keys (possibly containing multiple of each key value) that associates values of another type with the keys."
---

<p>std::unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; – A standard container composed of equivalent keys (possibly containing multiple of each key value) that associates values of another type with the keys.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unordered_map.h&gt;</code></pre><h3>Public Types</h3><p>using node_type</p><pre><code>typedef _Hashtable::key_type key_type
Public typedefs. typedef _Hashtable::value_type value_type
Public typedefs. typedef _Hashtable::mapped_type mapped_type
Public typedefs. typedef _Hashtable::hasher hasher
Public typedefs. typedef _Hashtable::key_equal key_equal
Public typedefs. typedef _Hashtable::allocator_type allocator_type
Public typedefs.
typedef _Hashtable::pointer pointer
Iterator-related typedefs. typedef _Hashtable::const_pointer const_pointer
Iterator-related typedefs. typedef _Hashtable::reference reference
Iterator-related typedefs. typedef _Hashtable::const_reference const_reference
Iterator-related typedefs. typedef _Hashtable::iterator iterator
Iterator-related typedefs. typedef _Hashtable::const_iterator const_iterator
Iterator-related typedefs. typedef _Hashtable::local_iterator local_iterator
Iterator-related typedefs. typedef _Hashtable::const_local_iterator const_local_iterator
Iterator-related typedefs. typedef _Hashtable::size_type size_type
Iterator-related typedefs. typedef _Hashtable::difference_type difference_type
Iterator-related typedefs.</code></pre><h3>Public Member Functions</h3><p>unordered_multimap ()=default Default constructor. template&lt;typename _InputIterator&gt; unordered_multimap (_InputIterator __first, _InputIterator __last, size_type __n, const allocator_type &amp;__a) template&lt;typename _InputIterator&gt; unordered_multimap (_InputIterator __first, _InputIterator __last, size_type __n, const hasher &amp;__hf, const allocator_type &amp;__a) template&lt;typename _InputIterator&gt; unordered_multimap (_InputIterator __first, _InputIterator __last, size_type __n=0, const hasher &amp;__hf=hasher(), const key_equal &amp;__eql=key_equal(), const allocator_type &amp;__a=allocator_type()) Builds an unordered_multimap from a range. unordered_multimap (const allocator_type &amp;__a) Creates an unordered_multimap with no elements. unordered_multimap (const unordered_multimap &amp;)=default Copy constructor. unordered_multimap (const unordered_multimap &amp;__ummap, const allocator_type &amp;__a) unordered_multimap (initializer_list&lt; value_type &gt; __l, size_type __n, const allocator_type &amp;__a) unordered_multimap (initializer_list&lt; value_type &gt; __l, size_type __n, const hasher &amp;__hf, const allocator_type &amp;__a) unordered_multimap (initializer_list&lt; value_type &gt; __l, size_type __n=0, const hasher &amp;__hf=hasher(), const key_equal &amp;__eql=key_equal(), const allocator_type &amp;__a=allocator_type()) Builds an unordered_multimap from an initializer_list. unordered_multimap (size_type __n, const allocator_type &amp;__a) unordered_multimap (size_type __n, const hasher &amp;__hf, const allocator_type &amp;__a) unordered_multimap (size_type __n, const hasher &amp;__hf=hasher(), const key_equal &amp;__eql=key_equal(), const allocator_type &amp;__a=allocator_type()) Default constructor creates no elements. unordered_multimap (unordered_multimap &amp;&amp;)=default Move constructor. unordered_multimap (unordered_multimap &amp;&amp;__ummap, const allocator_type &amp;__a) noexcept(noexcept(_Hashtable(std::move(__ummap._M_h), __a))) iterator begin () noexcept local_iterator begin (size_type __n) Returns a read/write iterator pointing to the first bucket element. size_type bucket (const key_type &amp;__key) const size_type bucket_count () const noexcept Returns the number of buckets of the unordered_multimap. size_type bucket_size (size_type __n) const void clear () noexcept template&lt;typename... _Args&gt; iterator emplace (_Args &amp;&amp;... __args) Attempts to build and insert a std::pair into the unordered_multimap. template&lt;typename... _Args&gt; iterator emplace_hint (const_iterator __pos, _Args &amp;&amp;... __args) Attempts to build and insert a std::pair into the unordered_multimap. bool empty () const noexcept Returns true if the unordered_multimap is empty. iterator end () noexcept local_iterator end (size_type __n) Returns a read/write iterator pointing to one past the last bucket elements. size_type erase (const key_type &amp;__x) Erases elements according to the provided key. iterator erase (const_iterator __first, const_iterator __last) Erases a [__first,__last) range of elements from an unordered_multimap. node_type extract (const key_type &amp;__key) Extract a node. node_type extract (const_iterator __pos) Extract a node. allocator_type get_allocator () const noexcept Returns the allocator object used by the unordered_multimap. hasher hash_function () const Returns the hash functor object with which the unordered_multimap was constructed. template&lt;typename _InputIterator&gt; void insert (_InputIterator __first, _InputIterator __last) A template function that attempts to insert a range of elements. iterator insert (const_iterator __hint, node_type &amp;&amp;__nh) Re-insert an extracted node. void insert (initializer_list&lt; value_type &gt; __l) Attempts to insert a list of elements into the unordered_multimap. iterator insert (node_type &amp;&amp;__nh) Re-insert an extracted node. key_equal key_eq () const Returns the key comparison object with which the unordered_multimap was constructed. float load_factor () const noexcept Returns the average number of elements per bucket. size_type max_bucket_count () const noexcept Returns the maximum number of buckets of the unordered_multimap. float max_load_factor () const noexcept Returns a positive number that the unordered_multimap tries to keep the load factor less than or equal to. void max_load_factor (float __z) Change the unordered_multimap maximum load factor. size_type max_size () const noexcept Returns the maximum size of the unordered_multimap. template&lt;typename _H2, typename _P2&gt; void merge (unordered_map&lt; _Key, _Tp, _H2, _P2, _Alloc &gt; &amp;&amp;__source) template&lt;typename _H2, typename _P2&gt; void merge (unordered_map&lt; _Key, _Tp, _H2, _P2, _Alloc &gt; &amp;__source) template&lt;typename _H2, typename _P2&gt; void merge (unordered_multimap&lt; _Key, _Tp, _H2, _P2, _Alloc &gt; &amp;&amp;__source) template&lt;typename _H2, typename _P2&gt; void merge (unordered_multimap&lt; _Key, _Tp, _H2, _P2, _Alloc &gt; &amp;__source) unordered_multimap &amp; operator= (const unordered_multimap &amp;)=default Copy assignment operator. unordered_multimap &amp; operator= (initializer_list&lt; value_type &gt; __l) Unordered_multimap list assignment operator. unordered_multimap &amp; operator= (unordered_multimap &amp;&amp;)=default Move assignment operator. void rehash (size_type __n) May rehash the unordered_multimap. void reserve (size_type __n) Prepare the unordered_multimap for a specified number of elements. size_type size () const noexcept Returns the size of the unordered_multimap. void swap (unordered_multimap &amp;__x) noexcept(noexcept(_M_h.swap(__x._M_h))) Swaps data with another unordered_multimap.</p><p>const_iterator begin () const noexcept const_iterator cbegin () const noexcept</p><p>const_iterator end () const noexcept const_iterator cend () const noexcept</p><p>iterator insert (const value_type &amp;__x) Inserts a std::pair into the unordered_multimap. iterator insert (value_type &amp;&amp;__x) Inserts a std::pair into the unordered_multimap. template&lt;typename _Pair&gt; __enable_if_t&lt; is_constructible&lt; value_type, _Pair &amp;&amp; &gt;::value, iterator &gt; insert (_Pair &amp;&amp;__x) Inserts a std::pair into the unordered_multimap.</p><p>iterator insert (const_iterator __hint, const value_type &amp;__x) Inserts a std::pair into the unordered_multimap. iterator insert (const_iterator __hint, value_type &amp;&amp;__x) Inserts a std::pair into the unordered_multimap. template&lt;typename _Pair&gt; __enable_if_t&lt; is_constructible&lt; value_type, _Pair &amp;&amp; &gt;::value, iterator &gt; insert (const_iterator __hint, _Pair &amp;&amp;__x) Inserts a std::pair into the unordered_multimap.</p><p>iterator erase (const_iterator __position) Erases an element from an unordered_multimap. iterator erase (iterator __position) Erases an element from an unordered_multimap.</p><p>iterator find (const key_type &amp;__x) Tries to locate an element in an unordered_multimap. const_iterator find (const key_type &amp;__x) const Tries to locate an element in an unordered_multimap.</p><p>size_type count (const key_type &amp;__x) const Finds the number of elements.</p><p>std::pair&lt; iterator, iterator &gt; equal_range (const key_type &amp;__x) Finds a subsequence matching given key. std::pair&lt; const_iterator, const_iterator &gt; equal_range (const key_type &amp;__x) const Finds a subsequence matching given key.</p><p>const_local_iterator begin (size_type __n) const Returns a read-only (constant) iterator pointing to the first bucket element. const_local_iterator cbegin (size_type __n) const Returns a read-only (constant) iterator pointing to the first bucket element.</p><p>const_local_iterator end (size_type __n) const Returns a read-only (constant) iterator pointing to one past the last bucket elements. const_local_iterator cend (size_type __n) const Returns a read-only (constant) iterator pointing to one past the last bucket elements.</p><h3>Friends</h3><p>template&lt;typename _Key1, typename _Tp1, typename _Hash1, typename _Pred1, typename _Alloc1&gt; bool operator== (const unordered_multimap&lt; _Key1, _Tp1, _Hash1, _Pred1, _Alloc1 &gt; &amp;, const unordered_multimap&lt; _Key1, _Tp1, _Hash1, _Pred1, _Alloc1 &gt; &amp;) template&lt;typename, typename, typename&gt; class std::_Hash_merge_helper</p><h2>Detailed Description</h2> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt;</h3>
<p>class std::unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;&quot;A standard container composed of equivalent keys (possibly containing multiple of each key value) that associates values of another type with the keys.</p>

<p><b>Template Parameters</b></p>
<p><i>_Key</i> Type of key objects.
<br/>
<i>_Tp</i> Type of mapped objects.
<br/>
<i>_Hash</i> Hashing function object type, defaults to hash&lt;_Value&gt;.
<br/>
<i>_Pred</i> Predicate function object type, defaults to equal_to&lt;_Value&gt;.
<br/>
<i>_Alloc</i> Allocator type, defaults to std::allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;.</p>
<p>Meets the requirements of a container, and unordered associative container</p>

<p>The resulting value type of the container is std::pair&lt;const _Key, _Tp&gt;.</p>

<p>Base is _Hashtable, dispatched at compile time via template alias __ummap_hashtable.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::allocator_type <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::allocator_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::const_iterator <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::const_iterator</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::const_local_iterator <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::const_local_iterator</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::const_pointer <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::const_pointer</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::const_reference <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::const_reference</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::difference_type <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::difference_type</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::hasher <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::hasher</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::iterator <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::iterator</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::key_equal <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::key_equal</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::key_type <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::key_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::local_iterator <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::local_iterator</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::mapped_type <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::mapped_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::pointer <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::pointer</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::reference <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::reference</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::size_type <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::size_type</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; typedef _Hashtable::value_type <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::value_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::unordered_multimap () [default]</h3>
<p>Default constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::unordered_multimap (<b>size_type</b> __n, const <b>hasher</b> &amp; __hf = <b>hasher</b>()<b>, const </b><b>key_equal</b><b> &amp; __eql = </b><b>key_equal</b>()<b>, const </b><b>allocator_type</b><b> &amp; __a = </b><b>allocator_type</b>()<b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Default constructor creates no elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Mnimal initial number of buckets.
<br/>
<i>__hf</i> A hash functor.
<br/>
<i>__eql</i> A key equality functor.
<br/>
<i>__a</i> An allocator object.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; template&lt;typename _InputIterator&gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::unordered_multimap (_InputIterator __first, _InputIterator __last, <b>size_type</b> __n = 0, const <b>hasher</b> &amp; __hf = <b>hasher</b>()<b>, const </b><b>key_equal</b><b> &amp; __eql = </b><b>key_equal</b>()<b>, const </b><b>allocator_type</b><b> &amp; __a = </b><b>allocator_type</b>()<b>)</b> [inline]<b></b></h3>
<p>Builds an unordered_multimap from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__n</i> Minimal initial number of buckets.
<br/>
<i>__hf</i> A hash functor.
<br/>
<i>__eql</i> A key equality functor.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create an unordered_multimap consisting of copies of the elements from [__first,__last). This is linear in N (where N is distance(__first,__last)).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::unordered_multimap (const unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp; ) [default]</h3>
<p>Copy constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::unordered_multimap (unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Move constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::unordered_multimap (const <b>allocator_type</b> &amp; __a) [inline], [explicit]</h3>
<p>Creates an unordered_multimap with no elements.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator object.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::unordered_multimap (<b>initializer_list</b>&lt; <b>value_type</b> &gt; __l, <b>size_type</b> __n = 0, const <b>hasher</b> &amp; __hf = <b>hasher</b>()<b>, const </b><b>key_equal</b><b> &amp; __eql = </b><b>key_equal</b>()<b>, const </b><b>allocator_type</b><b> &amp; __a = </b><b>allocator_type</b>()<b>)</b> [inline]<b></b></h3>
<p>Builds an unordered_multimap from an initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.
<br/>
<i>__n</i> Minimal initial number of buckets.
<br/>
<i>__hf</i> A hash functor.
<br/>
<i>__eql</i> A key equality functor.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create an unordered_multimap consisting of copies of the elements in the list. This is linear in N (where N is <i>__l.size()</i>).</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::begin () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points to the first element in the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>local_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::begin (<b>size_type</b> __n) [inline]</h3>
<p>Returns a read/write iterator pointing to the first bucket element.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The bucket index.</p>
<p><b>Returns</b></p>
<p>A read/write local iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_local_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::begin (<b>size_type</b> __n) const [inline]</h3>
<p>Returns a read-only (constant) iterator pointing to the first bucket element.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The bucket index.</p>
<p><b>Returns</b></p>
<p>A read-only local iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>size_type</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::bucket_count () const [inline], [noexcept]</h3>
<p>Returns the number of buckets of the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_local_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::cbegin (<b>size_type</b> __n) const [inline]</h3>
<p>Returns a read-only (constant) iterator pointing to the first bucket element.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The bucket index.</p>
<p><b>Returns</b></p>
<p>A read-only local iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the unordered_multimap.</p>
<p>Referenced by <b>std::unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::insert()</b>.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_local_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::cend (<b>size_type</b> __n) const [inline]</h3>
<p>Returns a read-only (constant) iterator pointing to one past the last bucket elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The bucket index.</p>
<p><b>Returns</b></p>
<p>A read-only local iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; void <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases all elements in an unordered_multimap. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>size_type</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::count (const <b>key_type</b> &amp; __x) const [inline]</h3>
<p>Finds the number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to count.</p>
<p><b>Returns</b></p>
<p>Number of elements with specified key.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; template&lt;typename... _Args&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::emplace (_Args &amp;&amp;... __args) [inline]</h3>
<p>Attempts to build and insert a std::pair into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__args</i> Arguments used to generate a new pair instance (see std::piecewise_contruct for passing arguments to each part of the pair constructor).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted pair.</p>
<p>This function attempts to build and insert a (key, value) pair into the unordered_multimap.</p>

<p>Insertion requires amortized constant time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; template&lt;typename... _Args&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::emplace_hint (<b>const_iterator</b> __pos, _Args &amp;&amp;... __args) [inline]</h3>
<p>Attempts to build and insert a std::pair into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__args</i> Arguments used to generate a new pair instance (see std::piecewise_contruct for passing arguments to each part of the pair constructor).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of the std::pair built from <i>__args</i>.</p>
<p>Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires amortized constant time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; bool <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the unordered_multimap is empty.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::end () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points one past the last element in the unordered_multimap.</p>
<p>Referenced by <b>std::unordered_multimap&lt; _Key, _Tp, _Hash, _Pred, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::extract()</b>.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>local_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::end (<b>size_type</b> __n) [inline]</h3>
<p>Returns a read/write iterator pointing to one past the last bucket elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The bucket index.</p>
<p><b>Returns</b></p>
<p>A read/write local iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_local_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::end (<b>size_type</b> __n) const [inline]</h3>
<p>Returns a read-only (constant) iterator pointing to one past the last bucket elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The bucket index.</p>
<p><b>Returns</b></p>
<p>A read-only local iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>std::pair</b>&lt; <b>iterator</b>, <b>iterator</b> &gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::equal_range (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Pair of iterators that possibly points to the subsequence matching given key.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>std::pair</b>&lt; <b>const_iterator</b>, <b>const_iterator</b> &gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::equal_range (const <b>key_type</b> &amp; __x) const [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Pair of iterators that possibly points to the subsequence matching given key.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>size_type</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::erase (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Erases elements according to the provided key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of elements to be erased.</p>
<p><b>Returns</b></p>
<p>The number of elements erased.</p>
<p>This function erases all the elements located by the given key from an unordered_multimap. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::erase (<b>const_iterator</b> __first, <b>const_iterator</b> __last) [inline]</h3>
<p>Erases a [__first,__last) range of elements from an unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the start of the range to be erased.
<br/>
<i>__last</i> Iterator pointing to the end of the range to be erased.</p>
<p><b>Returns</b></p>
<p>The iterator <i>__last</i>.</p>
<p>This function erases a sequence of elements from an unordered_multimap. Note that this function only erases the elements, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::erase (<b>const_iterator</b> __position) [inline]</h3>
<p>Erases an element from an unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator pointing to the element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element immediately following <i>__position</i> prior to the element being erased. If no such element exists, end() is returned.</p>
<p>This function erases an element, pointed to by the given iterator, from an unordered_multimap. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::erase (<b>iterator</b> __position) [inline]</h3>
<p>Erases an element from an unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator pointing to the element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element immediately following <i>__position</i> prior to the element being erased. If no such element exists, end() is returned.</p>
<p>This function erases an element, pointed to by the given iterator, from an unordered_multimap. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; node_type <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::extract (const <b>key_type</b> &amp; __key) [inline]</h3>
<p>Extract a node.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; node_type <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::extract (<b>const_iterator</b> __pos) [inline]</h3>
<p>Extract a node.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::find (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Tries to locate an element in an unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>const_iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::find (const <b>key_type</b> &amp; __x) const [inline]</h3>
<p>Tries to locate an element in an unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>allocator_type</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Returns the allocator object used by the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>hasher</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::hash_function () const [inline]</h3>
<p>Returns the hash functor object with which the unordered_multimap was constructed.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; template&lt;typename _InputIterator&gt; void <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>A template function that attempts to insert a range of elements.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the start of the range to be inserted.
<br/>
<i>__last</i> Iterator pointing to the end of the range.</p>
<p>Complexity similar to that of the range constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; template&lt;typename _Pair&gt; __enable_if_t&lt; <b>is_constructible</b>&lt; <b>value_type</b>, _Pair &amp;&amp; &gt;::value, <b>iterator</b> &gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (_Pair &amp;&amp; __x) [inline]</h3>
<p>Inserts a std::pair into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted pair.</p>
<p>Insertion requires amortized constant time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (const <b>value_type</b> &amp; __x) [inline]</h3>
<p>Inserts a std::pair into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted pair.</p>
<p>Insertion requires amortized constant time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; template&lt;typename _Pair&gt; __enable_if_t&lt; <b>is_constructible</b>&lt; <b>value_type</b>, _Pair &amp;&amp; &gt;::value, <b>iterator</b> &gt; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (<b>const_iterator</b> __hint, _Pair &amp;&amp; __x) [inline]</h3>
<p>Inserts a std::pair into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__hint</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of <i>__x</i> (may or may not be the pair passed in).</p>
<p>Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires amortized constant time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (<b>const_iterator</b> __hint, const <b>value_type</b> &amp; __x) [inline]</h3>
<p>Inserts a std::pair into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__hint</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of <i>__x</i> (may or may not be the pair passed in).</p>
<p>Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires amortized constant time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (<b>const_iterator</b> __hint, node_type &amp;&amp; __nh) [inline]</h3>
<p>Re-insert an extracted node.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (<b>const_iterator</b> __hint, <b>value_type</b> &amp;&amp; __x) [inline]</h3>
<p>Inserts a std::pair into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__hint</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of <i>__x</i> (may or may not be the pair passed in).</p>
<p>Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires amortized constant time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; void <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (<b>initializer_list</b>&lt; <b>value_type</b> &gt; __l) [inline]</h3>
<p>Attempts to insert a list of elements into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> A std::initializer_list&lt;value_type&gt; of elements to be inserted.</p>
<p>Complexity similar to that of the range constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (node_type &amp;&amp; __nh) [inline]</h3>
<p>Re-insert an extracted node.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>iterator</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::insert (<b>value_type</b> &amp;&amp; __x) [inline]</h3>
<p>Inserts a std::pair into the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted pair.</p>
<p>Insertion requires amortized constant time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>key_equal</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::key_eq () const [inline]</h3>
<p>Returns the key comparison object with which the unordered_multimap was constructed.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; float <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::load_factor () const [inline], [noexcept]</h3>
<p>Returns the average number of elements per bucket.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>size_type</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::max_bucket_count () const [inline], [noexcept]</h3>
<p>Returns the maximum number of buckets of the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; float <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::max_load_factor () const [inline], [noexcept]</h3>
<p>Returns a positive number that the unordered_multimap tries to keep the load factor less than or equal to.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; void <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::max_load_factor (float __z) [inline]</h3>
<p>Change the unordered_multimap maximum load factor.</p>
<p><b>Parameters</b></p>
<p><i>__z</i> The new maximum load factor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>size_type</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the maximum size of the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>unordered_multimap</b> &amp; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::operator= (const <b>unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp; ) [default]</h3>
<p>Copy assignment operator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>unordered_multimap</b> &amp; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::operator= (<b>initializer_list</b>&lt; <b>value_type</b> &gt; __l) [inline]</h3>
<p>Unordered_multimap list assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.</p>
<p>This function fills an unordered_multimap with copies of the elements in the initializer list <i>__l</i>.</p>

<p>Note that the assignment completely changes the unordered_multimap and that the resulting unordered_multimap's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>unordered_multimap</b> &amp; <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::operator= (<b>unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Move assignment operator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; void <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::rehash (<b>size_type</b> __n) [inline]</h3>
<p>May rehash the unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The new number of buckets.</p>
<p>Rehash will occur only if the new number of buckets respect the unordered_multimap maximum load factor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; void <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::reserve (<b>size_type</b> __n) [inline]</h3>
<p>Prepare the unordered_multimap for a specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of elements required.</p>
<p>Same as rehash(ceil(n / max_load_factor())).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; <b>size_type</b> <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the size of the unordered_multimap.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Hash = hash&lt;_Key&gt;, typename _Pred = equal_to&lt;_Key&gt;, typename _Alloc = allocator&lt;std::pair&lt;const _Key, _Tp&gt;&gt;&gt; void <b>std::unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt;::swap (<b>unordered_multimap</b>&lt; _Key, _Tp, _Hash, _Pred, _Alloc &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Swaps data with another unordered_multimap.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> An unordered_multimap of the same element and allocator types.</p>
<p>This exchanges the elements between two unordered_multimap in constant time. Note that the global std::swap() function is specialized such that std::swap(m1,m2) will feed to this function.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
