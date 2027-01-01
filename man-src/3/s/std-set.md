---
title: "std::set(3)"
name: "std-set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-set/"
description: "std::set< _Key, _Compare, _Alloc > – A standard container made up of unique keys, which can be retrieved in logarithmic time."
---

<p>std::set&lt; _Key, _Compare, _Alloc &gt; – A standard container made up of unique keys, which can be retrieved in logarithmic time.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_set.h&gt;</code></pre><h3>Public Types</h3><p>using insert_return_type using node_type</p><pre><code>typedef _Key key_type
Public typedefs. typedef _Key value_type
Public typedefs. typedef _Compare key_compare
Public typedefs. typedef _Compare value_compare
Public typedefs. typedef _Alloc allocator_type
Public typedefs.
typedef _Alloc_traits::pointer pointer
Iterator-related typedefs. typedef _Alloc_traits::const_pointer const_pointer
Iterator-related typedefs. typedef _Alloc_traits::reference reference
Iterator-related typedefs. typedef _Alloc_traits::const_reference const_reference
Iterator-related typedefs. typedef _Rep_type::const_iterator iterator
Iterator-related typedefs. typedef _Rep_type::const_iterator const_iterator
Iterator-related typedefs. typedef _Rep_type::const_reverse_iterator reverse_iterator
Iterator-related typedefs. typedef _Rep_type::const_reverse_iterator const_reverse_iterator
Iterator-related typedefs. typedef _Rep_type::size_type size_type
Iterator-related typedefs. typedef _Rep_type::difference_type difference_type
Iterator-related typedefs.</code></pre><h3>Public Member Functions</h3><p>set ()=default Default constructor creates no elements. template&lt;typename _InputIterator&gt; set (_InputIterator __first, _InputIterator __last) Builds a set from a range. template&lt;typename _InputIterator&gt; set (_InputIterator __first, _InputIterator __last, const _Compare &amp;__comp, const allocator_type &amp;__a=allocator_type()) Builds a set from a range. template&lt;typename _InputIterator&gt; set (_InputIterator __first, _InputIterator __last, const allocator_type &amp;__a) Allocator-extended range constructor. set (const _Compare &amp;__comp, const allocator_type &amp;__a=allocator_type()) Creates a set with no elements. set (const allocator_type &amp;__a) Allocator-extended default constructor. set (const set &amp;)=default Set copy constructor. set (const set &amp;__x, const allocator_type &amp;__a) Allocator-extended copy constructor. set (initializer_list&lt; value_type &gt; __l, const _Compare &amp;__comp=_Compare(), const allocator_type &amp;__a=allocator_type()) Builds a set from an initializer_list. set (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a) Allocator-extended initialier-list constructor. set (set &amp;&amp;)=default Set move constructor set (set &amp;&amp;__x, const allocator_type &amp;__a) noexcept(is_nothrow_copy_constructible&lt; _Compare &gt;::value &amp;&amp;_Alloc_traits::_S_always_equal()) Allocator-extended move constructor. ~set ()=default iterator begin () const noexcept iterator cbegin () const noexcept iterator cend () const noexcept void clear () noexcept reverse_iterator crbegin () const noexcept reverse_iterator crend () const noexcept template&lt;typename... _Args&gt; std::pair&lt; iterator, bool &gt; emplace (_Args &amp;&amp;... __args) Attempts to build and insert an element into the set. template&lt;typename... _Args&gt; iterator emplace_hint (const_iterator __pos, _Args &amp;&amp;... __args) Attempts to insert an element into the set. bool empty () const noexcept Returns true if the set is empty. iterator end () const noexcept size_type erase (const key_type &amp;__x) Erases elements according to the provided key. _GLIBCXX_ABI_TAG_CXX11 iterator erase (const_iterator __first, const_iterator __last) Erases a [__first,__last) range of elements from a set. _GLIBCXX_ABI_TAG_CXX11 iterator erase (const_iterator __position) Erases an element from a set. node_type extract (const key_type &amp;__x) Extract a node. node_type extract (const_iterator __pos) Extract a node. allocator_type get_allocator () const noexcept Returns the allocator object with which the set was constructed. template&lt;typename _InputIterator&gt; void insert (_InputIterator __first, _InputIterator __last) A template function that attempts to insert a range of elements. std::pair&lt; iterator, bool &gt; insert (const value_type &amp;__x) Attempts to insert an element into the set. iterator insert (const_iterator __hint, node_type &amp;&amp;__nh) Re-insert an extracted node. iterator insert (const_iterator __position, const value_type &amp;__x) Attempts to insert an element into the set. iterator insert (const_iterator __position, value_type &amp;&amp;__x) void insert (initializer_list&lt; value_type &gt; __l) Attempts to insert a list of elements into the set. insert_return_type insert (node_type &amp;&amp;__nh) Re-insert an extracted node. std::pair&lt; iterator, bool &gt; insert (value_type &amp;&amp;__x) key_compare key_comp () const Returns the comparison object with which the set was constructed. size_type max_size () const noexcept Returns the maximum size of the set. template&lt;typename _Compare1&gt; void merge (multiset&lt; _Key, _Compare1, _Alloc &gt; &amp;&amp;__source) template&lt;typename _Compare1&gt; void merge (multiset&lt; _Key, _Compare1, _Alloc &gt; &amp;__source) template&lt;typename _Compare1&gt; void merge (set&lt; _Key, _Compare1, _Alloc &gt; &amp;&amp;__source) template&lt;typename _Compare1&gt; void merge (set&lt; _Key, _Compare1, _Alloc &gt; &amp;__source) set &amp; operator= (const set &amp;)=default Set assignment operator. set &amp; operator= (initializer_list&lt; value_type &gt; __l) Set list assignment operator. set &amp; operator= (set &amp;&amp;)=default Move assignment operator. reverse_iterator rbegin () const noexcept reverse_iterator rend () const noexcept size_type size () const noexcept Returns the size of the set. void swap (set &amp;__x) noexcept(/*conditional */) Swaps data with another set. value_compare value_comp () const Returns the comparison object with which the set was constructed.</p><p>size_type count (const key_type &amp;__x) const Finds the number of elements. template&lt;typename _Kt&gt; auto count (const _Kt &amp;__x) const -&gt; decltype(_M_t._M_count_tr(__x)) Finds the number of elements.</p><p>iterator find (const key_type &amp;__x) Tries to locate an element in a set. const_iterator find (const key_type &amp;__x) const Tries to locate an element in a set. template&lt;typename _Kt&gt; auto find (const _Kt &amp;__x) -&gt; decltype(iterator{_M_t._M_find_tr(__x)}) Tries to locate an element in a set. template&lt;typename _Kt&gt; auto find (const _Kt &amp;__x) const -&gt; decltype(const_iterator{_M_t._M_find_tr(__x)}) Tries to locate an element in a set.</p><p>iterator lower_bound (const key_type &amp;__x) Finds the beginning of a subsequence matching given key. const_iterator lower_bound (const key_type &amp;__x) const Finds the beginning of a subsequence matching given key. template&lt;typename _Kt&gt; auto lower_bound (const _Kt &amp;__x) -&gt; decltype(iterator(_M_t._M_lower_bound_tr(__x))) Finds the beginning of a subsequence matching given key. template&lt;typename _Kt&gt; auto lower_bound (const _Kt &amp;__x) const -&gt; decltype(const_iterator(_M_t._M_lower_bound_tr(__x))) Finds the beginning of a subsequence matching given key.</p><p>iterator upper_bound (const key_type &amp;__x) Finds the end of a subsequence matching given key. const_iterator upper_bound (const key_type &amp;__x) const Finds the end of a subsequence matching given key. template&lt;typename _Kt&gt; auto upper_bound (const _Kt &amp;__x) -&gt; decltype(iterator(_M_t._M_upper_bound_tr(__x))) Finds the end of a subsequence matching given key. template&lt;typename _Kt&gt; auto upper_bound (const _Kt &amp;__x) const -&gt; decltype(iterator(_M_t._M_upper_bound_tr(__x))) Finds the end of a subsequence matching given key.</p><p>std::pair&lt; iterator, iterator &gt; equal_range (const key_type &amp;__x) Finds a subsequence matching given key. std::pair&lt; const_iterator, const_iterator &gt; equal_range (const key_type &amp;__x) const Finds a subsequence matching given key. template&lt;typename _Kt&gt; auto equal_range (const _Kt &amp;__x) -&gt; decltype(pair&lt; iterator, iterator &gt;(_M_t._M_equal_range_tr(__x))) Finds a subsequence matching given key. template&lt;typename _Kt&gt; auto equal_range (const _Kt &amp;__x) const -&gt; decltype(pair&lt; iterator, iterator &gt;(_M_t._M_equal_range_tr(__x))) Finds a subsequence matching given key.</p><h3>Friends</h3><p>template&lt;typename _K1, typename _C1, typename _A1&gt; bool operator&lt; (const set&lt; _K1, _C1, _A1 &gt; &amp;, const set&lt; _K1, _C1, _A1 &gt; &amp;) template&lt;typename _K1, typename _C1, typename _A1&gt; bool operator== (const set&lt; _K1, _C1, _A1 &gt; &amp;, const set&lt; _K1, _C1, _A1 &gt; &amp;) template&lt;typename, typename&gt; struct std::_Rb_tree_merge_helper</p><h2>Detailed Description</h2> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt;</h3>
<p>class std::set&lt; _Key, _Compare, _Alloc &gt;&quot;A standard container made up of unique keys, which can be retrieved in logarithmic time.</p>

<p><b>Template Parameters</b></p>
<p><i>_Key</i> Type of key objects.
<br/>
<i>_Compare</i> Comparison function object type, defaults to less&lt;_Key&gt;.
<br/>
<i>_Alloc</i> Allocator type, defaults to allocator&lt;_Key&gt;.</p>
<p>Meets the requirements of a container, a reversible container, and an associative container (using unique keys).</p>

<p>Sets support bidirectional iterators.</p>

<p>The private tree data is declared exactly the same way for set and multiset; the distinction is made entirely in how the tree functions are called (*_unique versus *_equal, same as the standard).</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Alloc <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::allocator_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Rep_type::const_iterator <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::const_iterator</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Alloc_traits::const_pointer <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::const_pointer</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Alloc_traits::const_reference <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::const_reference</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Rep_type::const_reverse_iterator <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::const_reverse_iterator</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Rep_type::difference_type <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::difference_type</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Rep_type::const_iterator <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::iterator</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Compare <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::key_compare</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Key <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::key_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Alloc_traits::pointer <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::pointer</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Alloc_traits::reference <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::reference</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Rep_type::const_reverse_iterator <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::reverse_iterator</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Rep_type::size_type <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::size_type</h3>
<p>Iterator-related typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Compare <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::value_compare</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; typedef _Key <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::value_type</h3>
<p>Public typedefs.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set () [default]</h3>
<p>Default constructor creates no elements.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (const _Compare &amp; __comp, const <b>allocator_type</b> &amp; __a = <b>allocator_type</b>()<b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Creates a set with no elements.</p>
<p><b>Parameters</b></p>
<p><i>__comp</i> Comparator to use.
<br/>
<i>__a</i> An allocator object.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _InputIterator&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Builds a set from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p>Create a set consisting of copies of the elements from [__first,__last). This is linear in N if the range is already sorted, and NlogN otherwise (where N is distance(__first,__last)).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _InputIterator&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (_InputIterator __first, _InputIterator __last, const _Compare &amp; __comp, const <b>allocator_type</b> &amp; __a = <b>allocator_type</b>()<b>)</b> [inline]<b></b></h3>
<p>Builds a set from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__comp</i> A comparison functor.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a set consisting of copies of the elements from [__first,__last). This is linear in N if the range is already sorted, and NlogN otherwise (where N is distance(__first,__last)).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (const set&lt; _Key, _Compare, _Alloc &gt; &amp; ) [default]</h3>
<p>Set copy constructor. Whether the allocator is copied depends on the allocator traits.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (set&lt; _Key, _Compare, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Set move constructor The newly-created set contains the exact contents of the moved instance. The moved instance is a valid, but unspecified, set.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (<b>initializer_list</b>&lt; <b>value_type</b> &gt; __l, const _Compare &amp; __comp = _Compare(), const <b>allocator_type</b> &amp; __a = <b>allocator_type</b>()<b>)</b> [inline]<b></b></h3>
<p>Builds a set from an initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.
<br/>
<i>__comp</i> A comparison functor.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a set consisting of copies of the elements in the list. This is linear in N if the list is already sorted, and NlogN otherwise (where N is <i>__l.size()</i>).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (const <b>allocator_type</b> &amp; __a) [inline], [explicit]</h3>
<p>Allocator-extended default constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (const set&lt; _Key, _Compare, _Alloc &gt; &amp; __x, const <b>allocator_type</b> &amp; __a) [inline]</h3>
<p>Allocator-extended copy constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (set&lt; _Key, _Compare, _Alloc &gt; &amp;&amp; __x, const <b>allocator_type</b> &amp; __a) [inline], [noexcept]</h3>
<p>Allocator-extended move constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (<b>initializer_list</b>&lt; <b>value_type</b> &gt; __l, const <b>allocator_type</b> &amp; __a) [inline]</h3>
<p>Allocator-extended initialier-list constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _InputIterator&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::set (_InputIterator __first, _InputIterator __last, const <b>allocator_type</b> &amp; __a) [inline]</h3>
<p>Allocator-extended range constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::~<b>set</b> () [default]</h3>
<p>The dtor only erases the elements, and note that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the set. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the set. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the set. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; void <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases all elements in a set. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::count (const _Kt &amp; __x) const-&gt;decltype(_M_t._M_count_tr(__x)) [inline]</h3>
<p>Finds the number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to located.</p>
<p><b>Returns</b></p>
<p>Number of elements with specified key.</p>
<p>This function only makes sense for multisets; for set the result will either be 0 (not present) or 1 (present).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>size_type</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::count (const <b>key_type</b> &amp; __x) const [inline]</h3>
<p>Finds the number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to located.</p>
<p><b>Returns</b></p>
<p>Number of elements with specified key.</p>
<p>This function only makes sense for multisets; for set the result will either be 0 (not present) or 1 (present).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>reverse_iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::crbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the last element in the set. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>reverse_iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::crend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last pair in the set. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename... _Args&gt; <b>std::pair</b>&lt; <b>iterator</b>, bool &gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::emplace (_Args &amp;&amp;... __args) [inline]</h3>
<p>Attempts to build and insert an element into the set.</p>
<p><b>Parameters</b></p>
<p><i>__args</i> Arguments used to generate an element.</p>
<p><b>Returns</b></p>
<p>A pair, of which the first element is an iterator that points to the possibly inserted element, and the second is a bool that is true if the element was actually inserted.</p>
<p>This function attempts to build and insert an element into the set. A set relies on unique keys and thus an element is only inserted if it is not already present in the set.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename... _Args&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::emplace_hint (<b>const_iterator</b> __pos, _Args &amp;&amp;... __args) [inline]</h3>
<p>Attempts to insert an element into the set.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> An iterator that serves as a hint as to where the element should be inserted.
<br/>
<i>__args</i> Arguments used to generate the element to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key equivalent to the one generated from <i>__args</i> (may or may not be the element itself).</p>
<p>This function is not concerned about whether the insertion took place, and thus does not return a boolean like the single-argument emplace() does. Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>For more on <i>hinting</i>, see: https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; bool <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the set is empty.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the set. Iteration is done in ascending order according to the keys.</p>
<p>Referenced by <b>std::set&lt; _Key, _Cmp, polymorphic_allocator&lt; _Key &gt; &gt;::extract()</b>.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::equal_range (const _Kt &amp; __x)-&gt;decltype(<b>pair</b>&lt; <b>iterator</b>, <b>iterator</b> &gt;(_M_t._M_equal_range_tr(__x))) [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Pair of iterators that possibly points to the subsequence matching given key.</p>
<p>This function is equivalent to</p>

<pre>std::make_pair(c.lower_bound(val),
               c.upper_bound(val))
</pre>
<p> <br/> (but is faster than making the calls separately).</p>

<p>This function probably only makes sense for multisets.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::equal_range (const _Kt &amp; __x) const-&gt;decltype(<b>pair</b>&lt; <b>iterator</b>, <b>iterator</b> &gt;(_M_t._M_equal_range_tr(__x))) [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Pair of iterators that possibly points to the subsequence matching given key.</p>
<p>This function is equivalent to</p>

<pre>std::make_pair(c.lower_bound(val),
               c.upper_bound(val))
</pre>
<p> <br/> (but is faster than making the calls separately).</p>

<p>This function probably only makes sense for multisets.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::pair</b>&lt; <b>iterator</b>, <b>iterator</b> &gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::equal_range (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Pair of iterators that possibly points to the subsequence matching given key.</p>
<p>This function is equivalent to</p>

<pre>std::make_pair(c.lower_bound(val),
               c.upper_bound(val))
</pre>
<p> <br/> (but is faster than making the calls separately).</p>

<p>This function probably only makes sense for multisets.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::pair</b>&lt; <b>const_iterator</b>, <b>const_iterator</b> &gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::equal_range (const <b>key_type</b> &amp; __x) const [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Pair of iterators that possibly points to the subsequence matching given key.</p>
<p>This function is equivalent to</p>

<pre>std::make_pair(c.lower_bound(val),
               c.upper_bound(val))
</pre>
<p> <br/> (but is faster than making the calls separately).</p>

<p>This function probably only makes sense for multisets.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>size_type</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::erase (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Erases elements according to the provided key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of element to be erased.</p>
<p><b>Returns</b></p>
<p>The number of elements erased.</p>
<p>This function erases all the elements located by the given key from a set. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; _GLIBCXX_ABI_TAG_CXX11 <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::erase (<b>const_iterator</b> __first, <b>const_iterator</b> __last) [inline]</h3>
<p>Erases a [__first,__last) range of elements from a set.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the start of the range to be erased.
<br/>
<i>__last</i> Iterator pointing to the end of the range to be erased.</p>
<p><b>Returns</b></p>
<p>The iterator <i>__last</i>.</p>
<p>This function erases a sequence of elements from a set. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; _GLIBCXX_ABI_TAG_CXX11 <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::erase (<b>const_iterator</b> __position) [inline]</h3>
<p>Erases an element from a set.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator pointing to the element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element immediately following <i>__position</i> prior to the element being erased. If no such element exists, end() is returned.</p>
<p>This function erases an element, pointed to by the given iterator, from a set. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; node_type <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::extract (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Extract a node.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; node_type <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::extract (<b>const_iterator</b> __pos) [inline]</h3>
<p>Extract a node.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::find (const _Kt &amp; __x)-&gt;decltype(<b>iterator</b>{_M_t._M_find_tr(__x)}) [inline]</h3>
<p>Tries to locate an element in a set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::find (const _Kt &amp; __x) const-&gt;decltype(<b>const_iterator</b>{_M_t._M_find_tr(__x)}) [inline]</h3>
<p>Tries to locate an element in a set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::find (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Tries to locate an element in a set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>const_iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::find (const <b>key_type</b> &amp; __x) const [inline]</h3>
<p>Tries to locate an element in a set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>allocator_type</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Returns the allocator object with which the set was constructed.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _InputIterator&gt; void <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::insert (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>A template function that attempts to insert a range of elements.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the start of the range to be inserted.
<br/>
<i>__last</i> Iterator pointing to the end of the range.</p>
<p>Complexity similar to that of the range constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::pair</b>&lt; <b>iterator</b>, bool &gt; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::insert (const <b>value_type</b> &amp; __x) [inline]</h3>
<p>Attempts to insert an element into the set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be inserted.</p>
<p><b>Returns</b></p>
<p>A pair, of which the first element is an iterator that points to the possibly inserted element, and the second is a bool that is true if the element was actually inserted.</p>
<p>This function attempts to insert an element into the set. A set relies on unique keys and thus an element is only inserted if it is not already present in the set.</p>

<p>Insertion requires logarithmic time.</p>
<p>Referenced by <b>std::set&lt; _Key, _Cmp, polymorphic_allocator&lt; _Key &gt; &gt;::insert()</b>.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::insert (<b>const_iterator</b> __hint, node_type &amp;&amp; __nh) [inline]</h3>
<p>Re-insert an extracted node.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::insert (<b>const_iterator</b> __position, const <b>value_type</b> &amp; __x) [inline]</h3>
<p>Attempts to insert an element into the set.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator that serves as a hint as to where the element should be inserted.
<br/>
<i>__x</i> Element to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of <i>__x</i> (may or may not be the element passed in).</p>
<p>This function is not concerned about whether the insertion took place, and thus does not return a boolean like the single-argument insert() does. Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>For more on <i>hinting</i>, see: https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; void <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::insert (<b>initializer_list</b>&lt; <b>value_type</b> &gt; __l) [inline]</h3>
<p>Attempts to insert a list of elements into the set.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> A std::initializer_list&lt;value_type&gt; of elements to be inserted.</p>
<p>Complexity similar to that of the range constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; insert_return_type <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::insert (node_type &amp;&amp; __nh) [inline]</h3>
<p>Re-insert an extracted node.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>key_compare</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::key_comp () const [inline]</h3>
<p>Returns the comparison object with which the set was constructed.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::lower_bound (const _Kt &amp; __x)-&gt;decltype(<b>iterator</b>(_M_t._M_lower_bound_tr(__x))) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::lower_bound (const _Kt &amp; __x) const-&gt;decltype(<b>const_iterator</b>(_M_t._M_lower_bound_tr(__x))) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::lower_bound (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>const_iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::lower_bound (const <b>key_type</b> &amp; __x) const [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>size_type</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the maximum size of the set.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>set</b> &amp; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::operator= (const <b>set</b>&lt; _Key, _Compare, _Alloc &gt; &amp; ) [default]</h3>
<p>Set assignment operator. Whether the allocator is copied depends on the allocator traits.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>set</b> &amp; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::operator= (<b>initializer_list</b>&lt; <b>value_type</b> &gt; __l) [inline]</h3>
<p>Set list assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.</p>
<p>This function fills a set with copies of the elements in the initializer list <i>__l</i>.</p>

<p>Note that the assignment completely changes the set and that the resulting set's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>set</b> &amp; <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::operator= (<b>set</b>&lt; _Key, _Compare, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Move assignment operator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>reverse_iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::rbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the last element in the set. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>reverse_iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::rend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last pair in the set. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>size_type</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the size of the set.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; void <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::swap (<b>set</b>&lt; _Key, _Compare, _Alloc &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Swaps data with another set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A set of the same element and allocator types.</p>
<p>This exchanges the elements between two sets in constant time. (It is only swapping a pointer, an integer, and an instance of the Compare type (which itself is often stateless and empty), so it should be quite fast.) Note that the global std::swap() function is specialized such that std::swap(s1,s2) will feed to this function.</p>

<p>Whether the allocators are swapped depends on the allocator traits.</p>
<p>Referenced by <b>std::swap()</b>.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::upper_bound (const _Kt &amp; __x)-&gt;decltype(<b>iterator</b>(_M_t._M_upper_bound_tr(__x))) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::upper_bound (const _Kt &amp; __x) const-&gt;decltype(<b>iterator</b>(_M_t._M_upper_bound_tr(__x))) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::upper_bound (const <b>key_type</b> &amp; __x) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>const_iterator</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::upper_bound (const <b>key_type</b> &amp; __x) const [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>value_compare</b> <b>std::set</b>&lt; _Key, _Compare, _Alloc &gt;::value_comp () const [inline]</h3>
<p>Returns the comparison object with which the set was constructed.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
