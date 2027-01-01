---
title: "std::map(3)"
name: "std-map"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-map/"
description: "std::map< _Key, _Tp, _Compare, _Alloc > – A standard container made up of (key,value) pairs, which can be retrieved based on a key, in logarithmic time."
---

<p>std::map&lt; _Key, _Tp, _Compare, _Alloc &gt; – A standard container made up of (key,value) pairs, which can be retrieved based on a key, in logarithmic time.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_map.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef _Rep_type::const_iterator const_iterator
typedef _Alloc_traits::const_pointer const_pointer
typedef _Alloc_traits::const_reference const_reference
typedef _Rep_type::const_reverse_iterator const_reverse_iterator
typedef _Rep_type::difference_type difference_type
using insert_return_type
typedef _Rep_type::iterator iterator
typedef _Compare key_compare
typedef _Key key_type
typedef _Tp mapped_type
using node_type
typedef _Alloc_traits::pointer pointer
typedef _Alloc_traits::reference reference
typedef _Rep_type::reverse_iterator reverse_iterator
typedef _Rep_type::size_type size_type
typedef std::pair&lt; const _Key, _Tp &gt; value_type</code></pre><h3>Public Member Functions</h3><p>map ()=default Default constructor creates no elements. template&lt;typename _InputIterator&gt; map (_InputIterator __first, _InputIterator __last) Builds a map from a range. template&lt;typename _InputIterator&gt; map (_InputIterator __first, _InputIterator __last, const _Compare &amp;__comp, const allocator_type &amp;__a=allocator_type()) Builds a map from a range. template&lt;typename _InputIterator&gt; map (_InputIterator __first, _InputIterator __last, const allocator_type &amp;__a) Allocator-extended range constructor. map (const _Compare &amp;__comp, const allocator_type &amp;__a=allocator_type()) Creates a map with no elements. map (const allocator_type &amp;__a) Allocator-extended default constructor. map (const map &amp;)=default Map copy constructor. map (const map &amp;__m, const allocator_type &amp;__a) Allocator-extended copy constructor. map (initializer_list&lt; value_type &gt; __l, const _Compare &amp;__comp=_Compare(), const allocator_type &amp;__a=allocator_type()) Builds a map from an initializer_list. map (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a) Allocator-extended initialier-list constructor. map (map &amp;&amp;)=default Map move constructor. map (map &amp;&amp;__m, const allocator_type &amp;__a) noexcept(is_nothrow_copy_constructible&lt; _Compare &gt;::value &amp;&amp;_Alloc_traits::_S_always_equal()) Allocator-extended move constructor. ~map ()=default mapped_type &amp; at (const key_type &amp;__k) Access to map data. const mapped_type &amp; at (const key_type &amp;__k) const const_iterator begin () const noexcept iterator begin () noexcept const_iterator cbegin () const noexcept const_iterator cend () const noexcept void clear () noexcept const_reverse_iterator crbegin () const noexcept const_reverse_iterator crend () const noexcept template&lt;typename... _Args&gt; std::pair&lt; iterator, bool &gt; emplace (_Args &amp;&amp;... __args) Attempts to build and insert a std::pair into the map. template&lt;typename... _Args&gt; iterator emplace_hint (const_iterator __pos, _Args &amp;&amp;... __args) Attempts to build and insert a std::pair into the map. bool empty () const noexcept const_iterator end () const noexcept iterator end () noexcept size_type erase (const key_type &amp;__x) Erases elements according to the provided key. iterator erase (const_iterator __first, const_iterator __last) Erases a [first,last) range of elements from a map. node_type extract (const key_type &amp;__x) Extract a node. node_type extract (const_iterator __pos) Extract a node. allocator_type get_allocator () const noexcept Get a copy of the memory allocation object. template&lt;typename _InputIterator&gt; void insert (_InputIterator __first, _InputIterator __last) Template function that attempts to insert a range of elements. iterator insert (const_iterator __hint, node_type &amp;&amp;__nh) Re-insert an extracted node. insert_return_type insert (node_type &amp;&amp;__nh) Re-insert an extracted node. void insert (std::initializer_list&lt; value_type &gt; __list) Attempts to insert a list of std::pairs into the map. template&lt;typename _Obj&gt; pair&lt; iterator, bool &gt; insert_or_assign (const key_type &amp;__k, _Obj &amp;&amp;__obj) Attempts to insert or assign a std::pair into the map. template&lt;typename _Obj&gt; iterator insert_or_assign (const_iterator __hint, const key_type &amp;__k, _Obj &amp;&amp;__obj) Attempts to insert or assign a std::pair into the map. template&lt;typename _Obj&gt; iterator insert_or_assign (const_iterator __hint, key_type &amp;&amp;__k, _Obj &amp;&amp;__obj) template&lt;typename _Obj&gt; pair&lt; iterator, bool &gt; insert_or_assign (key_type &amp;&amp;__k, _Obj &amp;&amp;__obj) key_compare key_comp () const size_type max_size () const noexcept template&lt;typename _Cmp2&gt; void merge (map&lt; _Key, _Tp, _Cmp2, _Alloc &gt; &amp;&amp;__source) template&lt;typename _Cmp2&gt; void merge (map&lt; _Key, _Tp, _Cmp2, _Alloc &gt; &amp;__source) template&lt;typename _Cmp2&gt; void merge (multimap&lt; _Key, _Tp, _Cmp2, _Alloc &gt; &amp;&amp;__source) template&lt;typename _Cmp2&gt; void merge (multimap&lt; _Key, _Tp, _Cmp2, _Alloc &gt; &amp;__source) map &amp; operator= (const map &amp;)=default Map assignment operator. map &amp; operator= (initializer_list&lt; value_type &gt; __l) Map list assignment operator. map &amp; operator= (map &amp;&amp;)=default Move assignment operator. mapped_type &amp; operator[] (const key_type &amp;__k) Subscript ( [] ) access to map data. mapped_type &amp; operator[] (key_type &amp;&amp;__k) const_reverse_iterator rbegin () const noexcept reverse_iterator rbegin () noexcept const_reverse_iterator rend () const noexcept reverse_iterator rend () noexcept size_type size () const noexcept void swap (map &amp;__x) noexcept(/*conditional */) Swaps data with another map. template&lt;typename... _Args&gt; pair&lt; iterator, bool &gt; try_emplace (const key_type &amp;__k, _Args &amp;&amp;... __args) Attempts to build and insert a std::pair into the map. template&lt;typename... _Args&gt; iterator try_emplace (const_iterator __hint, const key_type &amp;__k, _Args &amp;&amp;... __args) Attempts to build and insert a std::pair into the map. template&lt;typename... _Args&gt; iterator try_emplace (const_iterator __hint, key_type &amp;&amp;__k, _Args &amp;&amp;... __args) template&lt;typename... _Args&gt; pair&lt; iterator, bool &gt; try_emplace (key_type &amp;&amp;__k, _Args &amp;&amp;... __args) value_compare value_comp () const</p><p>std::pair&lt; iterator, bool &gt; insert (const value_type &amp;__x) Attempts to insert a std::pair into the map. std::pair&lt; iterator, bool &gt; insert (value_type &amp;&amp;__x) Attempts to insert a std::pair into the map. template&lt;typename _Pair&gt; __enable_if_t&lt; is_constructible&lt; value_type, _Pair &gt;::value, pair&lt; iterator, bool &gt; &gt; insert (_Pair &amp;&amp;__x) Attempts to insert a std::pair into the map.</p><p>iterator insert (const_iterator __position, const value_type &amp;__x) Attempts to insert a std::pair into the map. iterator insert (const_iterator __position, value_type &amp;&amp;__x) Attempts to insert a std::pair into the map. template&lt;typename _Pair&gt; __enable_if_t&lt; is_constructible&lt; value_type, _Pair &gt;::value, iterator &gt; insert (const_iterator __position, _Pair &amp;&amp;__x) Attempts to insert a std::pair into the map.</p><p>iterator erase (const_iterator __position) Erases an element from a map. _GLIBCXX_ABI_TAG_CXX11 iterator erase (iterator __position) Erases an element from a map.</p><p>iterator find (const key_type &amp;__x) Tries to locate an element in a map. template&lt;typename _Kt&gt; auto find (const _Kt &amp;__x) -&gt; decltype(_M_t._M_find_tr(__x)) Tries to locate an element in a map.</p><p>const_iterator find (const key_type &amp;__x) const Tries to locate an element in a map. template&lt;typename _Kt&gt; auto find (const _Kt &amp;__x) const -&gt; decltype(_M_t._M_find_tr(__x)) Tries to locate an element in a map.</p><p>size_type count (const key_type &amp;__x) const Finds the number of elements with given key. template&lt;typename _Kt&gt; auto count (const _Kt &amp;__x) const -&gt; decltype(_M_t._M_count_tr(__x)) Finds the number of elements with given key.</p><p>iterator lower_bound (const key_type &amp;__x) Finds the beginning of a subsequence matching given key. template&lt;typename _Kt&gt; auto lower_bound (const _Kt &amp;__x) -&gt; decltype(iterator(_M_t._M_lower_bound_tr(__x))) Finds the beginning of a subsequence matching given key.</p><p>const_iterator lower_bound (const key_type &amp;__x) const Finds the beginning of a subsequence matching given key. template&lt;typename _Kt&gt; auto lower_bound (const _Kt &amp;__x) const -&gt; decltype(const_iterator(_M_t._M_lower_bound_tr(__x))) Finds the beginning of a subsequence matching given key.</p><p>iterator upper_bound (const key_type &amp;__x) Finds the end of a subsequence matching given key. template&lt;typename _Kt&gt; auto upper_bound (const _Kt &amp;__x) -&gt; decltype(iterator(_M_t._M_upper_bound_tr(__x))) Finds the end of a subsequence matching given key.</p><p>const_iterator upper_bound (const key_type &amp;__x) const Finds the end of a subsequence matching given key. template&lt;typename _Kt&gt; auto upper_bound (const _Kt &amp;__x) const -&gt; decltype(const_iterator(_M_t._M_upper_bound_tr(__x))) Finds the end of a subsequence matching given key.</p><p>std::pair&lt; iterator, iterator &gt; equal_range (const key_type &amp;__x) Finds a subsequence matching given key. template&lt;typename _Kt&gt; auto equal_range (const _Kt &amp;__x) -&gt; decltype(pair&lt; iterator, iterator &gt;(_M_t._M_equal_range_tr(__x))) Finds a subsequence matching given key.</p><p>std::pair&lt; const_iterator, const_iterator &gt; equal_range (const key_type &amp;__x) const Finds a subsequence matching given key. template&lt;typename _Kt&gt; auto equal_range (const _Kt &amp;__x) const -&gt; decltype(pair&lt; const_iterator, const_iterator &gt;(_M_t._M_equal_range_tr(__x))) Finds a subsequence matching given key.</p><h3>Friends</h3><p>template&lt;typename _K1, typename _T1, typename _C1, typename _A1&gt; bool operator&lt; (const map&lt; _K1, _T1, _C1, _A1 &gt; &amp;, const map&lt; _K1, _T1, _C1, _A1 &gt; &amp;) template&lt;typename _K1, typename _T1, typename _C1, typename _A1&gt; bool operator== (const map&lt; _K1, _T1, _C1, _A1 &gt; &amp;, const map&lt; _K1, _T1, _C1, _A1 &gt; &amp;) template&lt;typename, typename&gt; struct std::_Rb_tree_merge_helper</p><h2>Detailed Description</h2> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt;</h3>
<p>class std::map&lt; _Key, _Tp, _Compare, _Alloc &gt;&quot;A standard container made up of (key,value) pairs, which can be retrieved based on a key, in logarithmic time.</p>

<p><b>Template Parameters</b></p>
<p><i>_Key</i> Type of key objects.
<br/>
<i>_Tp</i> Type of mapped objects.
<br/>
<i>_Compare</i> Comparison function object type, defaults to less&lt;_Key&gt;.
<br/>
<i>_Alloc</i> Allocator type, defaults to allocator&lt;pair&lt;const _Key, _Tp&gt;.</p>
<p>Meets the requirements of a container, a reversible container, and an associative container (using unique keys). For a map&lt;Key,T&gt; the key_type is Key, the mapped_type is T, and the value_type is std::pair&lt;const Key,T&gt;.</p>

<p>Maps support bidirectional iterators.</p>

<p>The private tree data is declared exactly the same way for map and multimap; the distinction is made entirely in how the tree functions are called (*_unique versus *_equal, same as the standard).</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map () [default]</h3>
<p>Default constructor creates no elements.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (const _Compare &amp; __comp, const allocator_type &amp; __a = allocator_type()) [inline], [explicit]</h3>
<p>Creates a map with no elements.</p>
<p><b>Parameters</b></p>
<p><i>__comp</i> A comparison object.
<br/>
<i>__a</i> An allocator object.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (const map&lt; _Key, _Tp, _Compare, _Alloc &gt; &amp; ) [default]</h3>
<p>Map copy constructor. Whether the allocator is copied depends on the allocator traits.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (map&lt; _Key, _Tp, _Compare, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Map move constructor. The newly-created map contains the exact contents of the moved instance. The moved instance is a valid, but unspecified, map.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (<b>initializer_list</b>&lt; value_type &gt; __l, const _Compare &amp; __comp = _Compare(), const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a map from an initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.
<br/>
<i>__comp</i> A comparison object.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a map consisting of copies of the elements in the initializer_list <i>__l</i>. This is linear in N if the range is already sorted, and NlogN otherwise (where N is <i>__l.size()</i>).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (const allocator_type &amp; __a) [inline], [explicit]</h3>
<p>Allocator-extended default constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (const map&lt; _Key, _Tp, _Compare, _Alloc &gt; &amp; __m, const allocator_type &amp; __a) [inline]</h3>
<p>Allocator-extended copy constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (map&lt; _Key, _Tp, _Compare, _Alloc &gt; &amp;&amp; __m, const allocator_type &amp; __a) [inline], [noexcept]</h3>
<p>Allocator-extended move constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (<b>initializer_list</b>&lt; value_type &gt; __l, const allocator_type &amp; __a) [inline]</h3>
<p>Allocator-extended initialier-list constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _InputIterator&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (_InputIterator __first, _InputIterator __last, const allocator_type &amp; __a) [inline]</h3>
<p>Allocator-extended range constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _InputIterator&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Builds a map from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p>Create a map consisting of copies of the elements from [__first,__last). This is linear in N if the range is already sorted, and NlogN otherwise (where N is distance(__first,__last)).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _InputIterator&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::map (_InputIterator __first, _InputIterator __last, const _Compare &amp; __comp, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a map from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__comp</i> A comparison functor.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a map consisting of copies of the elements from [__first,__last). This is linear in N if the range is already sorted, and NlogN otherwise (where N is distance(__first,__last)).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::~<b>map</b> () [default]</h3>
<p>The dtor only erases the elements, and note that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; mapped_type &amp; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::at (const key_type &amp; __k) [inline]</h3>
<p>Access to map data.</p>
<p><b>Parameters</b></p>
<p><i>__k</i> The key for which data should be retrieved.</p>
<p><b>Returns</b></p>
<p>A reference to the data whose key is equivalent to <i>__k</i>, if such a data is present in the map.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If no such data is present.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first pair in the map. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::begin () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points to the first pair in the map. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first pair in the map. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last pair in the map. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; void <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases all elements in a map. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::count (const _Kt &amp; __x) const-&gt;decltype(_M_t._M_count_tr(__x)) [inline]</h3>
<p>Finds the number of elements with given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pairs to be located.</p>
<p><b>Returns</b></p>
<p>Number of elements with specified key.</p>
<p>This function only makes sense for multimaps; for map the result will either be 0 (not present) or 1 (present).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; size_type <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::count (const key_type &amp; __x) const [inline]</h3>
<p>Finds the number of elements with given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pairs to be located.</p>
<p><b>Returns</b></p>
<p>Number of elements with specified key.</p>
<p>This function only makes sense for multimaps; for map the result will either be 0 (not present) or 1 (present).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_reverse_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::crbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last pair in the map. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_reverse_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::crend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first pair in the map. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename... _Args&gt; <b>std::pair</b>&lt; iterator, bool &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::emplace (_Args &amp;&amp;... __args) [inline]</h3>
<p>Attempts to build and insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__args</i> Arguments used to generate a new pair instance (see std::piecewise_contruct for passing arguments to each part of the pair constructor).</p>
<p><b>Returns</b></p>
<p>A pair, of which the first element is an iterator that points to the possibly inserted pair, and the second is a bool that is true if the pair was actually inserted.</p>
<p>This function attempts to build and insert a (key, value) pair into the map. A map relies on unique keys and thus a pair is only inserted if its first element (the key) is not already present in the map.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename... _Args&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::emplace_hint (const_iterator __pos, _Args &amp;&amp;... __args) [inline]</h3>
<p>Attempts to build and insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__args</i> Arguments used to generate a new pair instance (see std::piecewise_contruct for passing arguments to each part of the pair constructor).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of the std::pair built from <i>__args</i> (may or may not be that std::pair).</p>
<p>This function is not concerned about whether the insertion took place, and thus does not return a boolean like the single-argument emplace() does. Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p>
<p>Referenced by <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::insert_or_assign()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::insert_or_assign()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::try_emplace()</b>, and <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::try_emplace()</b>.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; bool <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the map is empty. (Thus begin() would equal end().)</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last pair in the map. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::end () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points one past the last pair in the map. Iteration is done in ascending order according to the keys.</p>
<p>Referenced by <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::at()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::extract()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::insert_or_assign()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::operator[]()</b>, and <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::try_emplace()</b>.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::equal_range (const _Kt &amp; __x)-&gt;decltype(<b>pair</b>&lt; iterator, iterator &gt;(_M_t._M_equal_range_tr(__x))) [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pairs to be located.</p>
<p><b>Returns</b></p>
<p>Pair of iterators that possibly points to the subsequence matching given key.</p>
<p>This function is equivalent to</p>

<pre>std::make_pair(c.lower_bound(val),
               c.upper_bound(val))
</pre>
<p> <br/> (but is faster than making the calls separately).</p>

<p>This function probably only makes sense for multimaps.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::equal_range (const _Kt &amp; __x) const-&gt;decltype(<b>pair</b>&lt; const_iterator, const_iterator &gt;(_M_t._M_equal_range_tr(__x))) [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pairs to be located.</p>
<p><b>Returns</b></p>
<p>Pair of read-only (constant) iterators that possibly points to the subsequence matching given key.</p>
<p>This function is equivalent to</p>

<pre>std::make_pair(c.lower_bound(val),
               c.upper_bound(val))
</pre>
<p> <br/> (but is faster than making the calls separately).</p>

<p>This function probably only makes sense for multimaps.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::pair</b>&lt; iterator, iterator &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::equal_range (const key_type &amp; __x) [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pairs to be located.</p>
<p><b>Returns</b></p>
<p>Pair of iterators that possibly points to the subsequence matching given key.</p>
<p>This function is equivalent to</p>

<pre>std::make_pair(c.lower_bound(val),
               c.upper_bound(val))
</pre>
<p> <br/> (but is faster than making the calls separately).</p>

<p>This function probably only makes sense for multimaps.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::pair</b>&lt; const_iterator, const_iterator &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::equal_range (const key_type &amp; __x) const [inline]</h3>
<p>Finds a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pairs to be located.</p>
<p><b>Returns</b></p>
<p>Pair of read-only (constant) iterators that possibly points to the subsequence matching given key.</p>
<p>This function is equivalent to</p>

<pre>std::make_pair(c.lower_bound(val),
               c.upper_bound(val))
</pre>
<p> <br/> (but is faster than making the calls separately).</p>

<p>This function probably only makes sense for multimaps.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; size_type <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::erase (const key_type &amp; __x) [inline]</h3>
<p>Erases elements according to the provided key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of element to be erased.</p>
<p><b>Returns</b></p>
<p>The number of elements erased.</p>
<p>This function erases all the elements located by the given key from a map. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::erase (const_iterator __first, const_iterator __last) [inline]</h3>
<p>Erases a [first,last) range of elements from a map.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the start of the range to be erased.
<br/>
<i>__last</i> Iterator pointing to the end of the range to be erased.</p>
<p><b>Returns</b></p>
<p>The iterator <i>__last</i>.</p>
<p>This function erases a sequence of elements from a map. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::erase (const_iterator __position) [inline]</h3>
<p>Erases an element from a map.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator pointing to the element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element immediately following <i>position</i> prior to the element being erased. If no such element exists, end() is returned.</p>
<p>This function erases an element, pointed to by the given iterator, from a map. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; _GLIBCXX_ABI_TAG_CXX11 iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::erase (iterator __position) [inline]</h3>
<p>Erases an element from a map.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator pointing to the element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element immediately following <i>position</i> prior to the element being erased. If no such element exists, end() is returned.</p>
<p>This function erases an element, pointed to by the given iterator, from a map. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; node_type <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::extract (const key_type &amp; __x) [inline]</h3>
<p>Extract a node.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; node_type <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::extract (const_iterator __pos) [inline]</h3>
<p>Extract a node.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::find (const _Kt &amp; __x)-&gt;decltype(_M_t._M_find_tr(__x)) [inline]</h3>
<p>Tries to locate an element in a map.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after pair. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::find (const _Kt &amp; __x) const-&gt;decltype(_M_t._M_find_tr(__x)) [inline]</h3>
<p>Tries to locate an element in a map.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns a constant iterator pointing to the sought after pair. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::find (const key_type &amp; __x) [inline]</h3>
<p>Tries to locate an element in a map.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after pair. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::find (const key_type &amp; __x) const [inline]</h3>
<p>Tries to locate an element in a map.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns a constant iterator pointing to the sought after pair. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; allocator_type <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Get a copy of the memory allocation object.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _InputIterator&gt; void <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Template function that attempts to insert a range of elements.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the start of the range to be inserted.
<br/>
<i>__last</i> Iterator pointing to the end of the range.</p>
<p>Complexity similar to that of the range constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Pair&gt; __enable_if_t&lt; <b>is_constructible</b>&lt; value_type, _Pair &gt;::value, <b>pair</b>&lt; iterator, bool &gt; &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (_Pair &amp;&amp; __x) [inline]</h3>
<p>Attempts to insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>A pair, of which the first element is an iterator that points to the possibly inserted pair, and the second is a bool that is true if the pair was actually inserted.</p>
<p>This function attempts to insert a (key, value) pair into the map. A map relies on unique keys and thus a pair is only inserted if its first element (the key) is not already present in the map.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::pair</b>&lt; iterator, bool &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (const value_type &amp; __x) [inline]</h3>
<p>Attempts to insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>A pair, of which the first element is an iterator that points to the possibly inserted pair, and the second is a bool that is true if the pair was actually inserted.</p>
<p>This function attempts to insert a (key, value) pair into the map. A map relies on unique keys and thus a pair is only inserted if its first element (the key) is not already present in the map.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (const_iterator __hint, node_type &amp;&amp; __nh) [inline]</h3>
<p>Re-insert an extracted node.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Pair&gt; __enable_if_t&lt; <b>is_constructible</b>&lt; value_type, _Pair &gt;::value, iterator &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (const_iterator __position, _Pair &amp;&amp; __x) [inline]</h3>
<p>Attempts to insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of <i>__x</i> (may or may not be the pair passed in).</p>
<p>This function is not concerned about whether the insertion took place, and thus does not return a boolean like the single-argument insert() does. Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (const_iterator __position, const value_type &amp; __x) [inline]</h3>
<p>Attempts to insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of <i>__x</i> (may or may not be the pair passed in).</p>
<p>This function is not concerned about whether the insertion took place, and thus does not return a boolean like the single-argument insert() does. Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (const_iterator __position, value_type &amp;&amp; __x) [inline]</h3>
<p>Attempts to insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of <i>__x</i> (may or may not be the pair passed in).</p>
<p>This function is not concerned about whether the insertion took place, and thus does not return a boolean like the single-argument insert() does. Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; insert_return_type <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (node_type &amp;&amp; __nh) [inline]</h3>
<p>Re-insert an extracted node.</p>
<p>Referenced by <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::insert()</b>, and <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::operator[]()</b>.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; void <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (<b>std::initializer_list</b>&lt; value_type &gt; __list) [inline]</h3>
<p>Attempts to insert a list of std::pairs into the map.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> A std::initializer_list&lt;value_type&gt; of pairs to be inserted.</p>
<p>Complexity similar to that of the range constructor.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>std::pair</b>&lt; iterator, bool &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert (value_type &amp;&amp; __x) [inline]</h3>
<p>Attempts to insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Pair to be inserted (see std::make_pair for easy creation of pairs).</p>
<p><b>Returns</b></p>
<p>A pair, of which the first element is an iterator that points to the possibly inserted pair, and the second is a bool that is true if the pair was actually inserted.</p>
<p>This function attempts to insert a (key, value) pair into the map. A map relies on unique keys and thus a pair is only inserted if its first element (the key) is not already present in the map.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Obj&gt; <b>pair</b>&lt; iterator, bool &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert_or_assign (const key_type &amp; __k, _Obj &amp;&amp; __obj) [inline]</h3>
<p>Attempts to insert or assign a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__k</i> Key to use for finding a possibly existing pair in the map.
<br/>
<i>__obj</i> Argument used to generate the .second for a pair instance.</p>
<p><b>Returns</b></p>
<p>A pair, of which the first element is an iterator that points to the possibly inserted pair, and the second is a bool that is true if the pair was actually inserted.</p>
<p>This function attempts to insert a (key, value) pair into the map. A map relies on unique keys and thus a pair is only inserted if its first element (the key) is not already present in the map. If the pair was already in the map, the .second of the pair is assigned from __obj.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Obj&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::insert_or_assign (const_iterator __hint, const key_type &amp; __k, _Obj &amp;&amp; __obj) [inline]</h3>
<p>Attempts to insert or assign a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__hint</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__k</i> Key to use for finding a possibly existing pair in the map.
<br/>
<i>__obj</i> Argument used to generate the .second for a pair instance.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of <i>__x</i> (may or may not be the pair passed in).</p>
<p>This function attempts to insert a (key, value) pair into the map. A map relies on unique keys and thus a pair is only inserted if its first element (the key) is not already present in the map. If the pair was already in the map, the .second of the pair is assigned from __obj.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; key_compare <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::key_comp () const [inline]</h3>
<p>Returns the key comparison object out of which the map was constructed.</p>
<p>Referenced by <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::at()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::insert_or_assign()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::operator[]()</b>, and <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::try_emplace()</b>.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::lower_bound (const _Kt &amp; __x)-&gt;decltype(iterator(_M_t._M_lower_bound_tr(__x))) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::lower_bound (const _Kt &amp; __x) const-&gt;decltype(const_iterator(_M_t._M_lower_bound_tr(__x))) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::lower_bound (const key_type &amp; __x) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p>
<p>Referenced by <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::at()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::insert_or_assign()</b>, <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::operator[]()</b>, and <b>std::map&lt; _Key, _Tp, _Cmp, polymorphic_allocator&lt; pair&lt; const _Key, _Tp &gt; &gt; &gt;::try_emplace()</b>.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::lower_bound (const key_type &amp; __x) const [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; size_type <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the maximum size of the map.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>map</b> &amp; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::operator= (const <b>map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt; &amp; ) [default]</h3>
<p>Map assignment operator. Whether the allocator is copied depends on the allocator traits.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>map</b> &amp; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::operator= (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Map list assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.</p>
<p>This function fills a map with copies of the elements in the initializer list <i>__l</i>.</p>

<p>Note that the assignment completely changes the map and that the resulting map's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; <b>map</b> &amp; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::operator= (<b>map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Move assignment operator.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; mapped_type &amp; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::operator[] (const key_type &amp; __k) [inline]</h3>
<p>Subscript ( [] ) access to map data.</p>
<p><b>Parameters</b></p>
<p><i>__k</i> The key for which data should be retrieved.</p>
<p><b>Returns</b></p>
<p>A reference to the data of the (key,data) pair.</p>
<p>Allows for easy lookup with the subscript ( [] ) operator. Returns data associated with the key specified in subscript. If the key does not exist, a pair with that key is created using default values, which is then returned.</p>

<p>Lookup requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_reverse_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::rbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last pair in the map. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; reverse_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::rbegin () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to the last pair in the map. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_reverse_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::rend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first pair in the map. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; reverse_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::rend () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to one before the first pair in the map. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; size_type <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the size of the map.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; void <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::swap (<b>map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Swaps data with another map.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A map of the same element and allocator types.</p>
<p>This exchanges the elements between two maps in constant time. (It is only swapping a pointer, an integer, and an instance of the Compare type (which itself is often stateless and empty), so it should be quite fast.) Note that the global std::swap() function is specialized such that std::swap(m1,m2) will feed to this function.</p>

<p>Whether the allocators are swapped depends on the allocator traits.</p>
<p>Referenced by <b>std::swap()</b>.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename... _Args&gt; <b>pair</b>&lt; iterator, bool &gt; <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::try_emplace (const key_type &amp; __k, _Args &amp;&amp;... __args) [inline]</h3>
<p>Attempts to build and insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__k</i> Key to use for finding a possibly existing pair in the map.
<br/>
<i>__args</i> Arguments used to generate the .second for a new pair instance.</p>
<p><b>Returns</b></p>
<p>A pair, of which the first element is an iterator that points to the possibly inserted pair, and the second is a bool that is true if the pair was actually inserted.</p>
<p>This function attempts to build and insert a (key, value) pair into the map. A map relies on unique keys and thus a pair is only inserted if its first element (the key) is not already present in the map. If a pair is not inserted, this function has no effect.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename... _Args&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::try_emplace (const_iterator __hint, const key_type &amp; __k, _Args &amp;&amp;... __args) [inline]</h3>
<p>Attempts to build and insert a std::pair into the map.</p>
<p><b>Parameters</b></p>
<p><i>__hint</i> An iterator that serves as a hint as to where the pair should be inserted.
<br/>
<i>__k</i> Key to use for finding a possibly existing pair in the map.
<br/>
<i>__args</i> Arguments used to generate the .second for a new pair instance.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the element with key of the std::pair built from <i>__args</i> (may or may not be that std::pair).</p>
<p>This function is not concerned about whether the insertion took place, and thus does not return a boolean like the single-argument try_emplace() does. However, if insertion did not take place, this function has no effect. Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::upper_bound (const _Kt &amp; __x)-&gt;decltype(iterator(_M_t._M_upper_bound_tr(__x))) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; template&lt;typename _Kt&gt; auto <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::upper_bound (const _Kt &amp; __x) const-&gt;decltype(const_iterator(_M_t._M_upper_bound_tr(__x))) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) iterator pointing to first iterator greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::upper_bound (const key_type &amp; __x) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; const_iterator <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::upper_bound (const key_type &amp; __x) const [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of (key, value) pair to be located.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) iterator pointing to first iterator greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Tp, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;std::pair&lt;const _Key, _Tp&gt; &gt;&gt; value_compare <b>std::map</b>&lt; _Key, _Tp, _Compare, _Alloc &gt;::value_comp () const [inline]</h3>
<p>Returns a value comparison object, built from the key comparison object out of which the map was constructed.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
