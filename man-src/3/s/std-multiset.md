---
title: "std::multiset(3)"
name: "std-multiset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-multiset/"
description: "std::multiset< _Key, _Compare, _Alloc > – A standard container made up of elements, which can be retrieved in logarithmic time."
---

<p>std::multiset&lt; _Key, _Compare, _Alloc &gt; – A standard container made up of elements, which can be retrieved in logarithmic time.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_multiset.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef _Rep_type::const_iterator const_iterator
typedef _Alloc_traits::const_pointer const_pointer
typedef _Alloc_traits::const_reference const_reference
typedef _Rep_type::const_reverse_iterator const_reverse_iterator
typedef _Rep_type::difference_type difference_type
typedef _Rep_type::const_iterator iterator
typedef _Compare key_compare
typedef _Key key_type
using node_type
typedef _Alloc_traits::pointer pointer
typedef _Alloc_traits::reference reference
typedef _Rep_type::const_reverse_iterator reverse_iterator
typedef _Rep_type::size_type size_type
typedef _Compare value_compare
typedef _Key value_type</code></pre><h3>Public Member Functions</h3><p>multiset ()=default Default constructor creates no elements. template&lt;typename _InputIterator&gt; multiset (_InputIterator __first, _InputIterator __last) Builds a multiset from a range. template&lt;typename _InputIterator&gt; multiset (_InputIterator __first, _InputIterator __last, const _Compare &amp;__comp, const allocator_type &amp;__a=allocator_type()) Builds a multiset from a range. template&lt;typename _InputIterator&gt; multiset (_InputIterator __first, _InputIterator __last, const allocator_type &amp;__a) Allocator-extended range constructor. multiset (const _Compare &amp;__comp, const allocator_type &amp;__a=allocator_type()) Creates a multiset with no elements. multiset (const allocator_type &amp;__a) Allocator-extended default constructor. multiset (const multiset &amp;)=default Multiset copy constructor. multiset (const multiset &amp;__m, const allocator_type &amp;__a) Allocator-extended copy constructor. multiset (initializer_list&lt; value_type &gt; __l, const _Compare &amp;__comp=_Compare(), const allocator_type &amp;__a=allocator_type()) Builds a multiset from an initializer_list. multiset (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a) Allocator-extended initialier-list constructor. multiset (multiset &amp;&amp;)=default Multiset move constructor. multiset (multiset &amp;&amp;__m, const allocator_type &amp;__a) noexcept(is_nothrow_copy_constructible&lt; _Compare &gt;::value &amp;&amp;_Alloc_traits::_S_always_equal()) Allocator-extended move constructor. ~multiset ()=default iterator begin () const noexcept iterator cbegin () const noexcept iterator cend () const noexcept void clear () noexcept reverse_iterator crbegin () const noexcept reverse_iterator crend () const noexcept template&lt;typename... _Args&gt; iterator emplace (_Args &amp;&amp;... __args) Builds and inserts an element into the multiset. template&lt;typename... _Args&gt; iterator emplace_hint (const_iterator __pos, _Args &amp;&amp;... __args) Builds and inserts an element into the multiset. bool empty () const noexcept Returns true if the set is empty. iterator end () const noexcept size_type erase (const key_type &amp;__x) Erases elements according to the provided key. _GLIBCXX_ABI_TAG_CXX11 iterator erase (const_iterator __first, const_iterator __last) Erases a [first,last) range of elements from a multiset. _GLIBCXX_ABI_TAG_CXX11 iterator erase (const_iterator __position) Erases an element from a multiset. node_type extract (const key_type &amp;__x) Extract a node. node_type extract (const_iterator __pos) Extract a node. allocator_type get_allocator () const noexcept Returns the memory allocation object. template&lt;typename _InputIterator&gt; void insert (_InputIterator __first, _InputIterator __last) A template function that tries to insert a range of elements. iterator insert (const value_type &amp;__x) Inserts an element into the multiset. iterator insert (const_iterator __hint, node_type &amp;&amp;__nh) Re-insert an extracted node. iterator insert (const_iterator __position, const value_type &amp;__x) Inserts an element into the multiset. iterator insert (const_iterator __position, value_type &amp;&amp;__x) void insert (initializer_list&lt; value_type &gt; __l) Attempts to insert a list of elements into the multiset. iterator insert (node_type &amp;&amp;__nh) Re-insert an extracted node. iterator insert (value_type &amp;&amp;__x) key_compare key_comp () const Returns the comparison object. size_type max_size () const noexcept Returns the maximum size of the set. template&lt;typename _Compare1&gt; void merge (multiset&lt; _Key, _Compare1, _Alloc &gt; &amp;&amp;__source) template&lt;typename _Compare1&gt; void merge (multiset&lt; _Key, _Compare1, _Alloc &gt; &amp;__source) template&lt;typename _Compare1&gt; void merge (set&lt; _Key, _Compare1, _Alloc &gt; &amp;&amp;__source) template&lt;typename _Compare1&gt; void merge (set&lt; _Key, _Compare1, _Alloc &gt; &amp;__source) multiset &amp; operator= (const multiset &amp;)=default Multiset assignment operator. multiset &amp; operator= (initializer_list&lt; value_type &gt; __l) Multiset list assignment operator. multiset &amp; operator= (multiset &amp;&amp;)=default Move assignment operator. reverse_iterator rbegin () const noexcept reverse_iterator rend () const noexcept size_type size () const noexcept Returns the size of the set. void swap (multiset &amp;__x) noexcept(/*conditional */) Swaps data with another multiset. value_compare value_comp () const Returns the comparison object.</p><p>size_type count (const key_type &amp;__x) const Finds the number of elements with given key. template&lt;typename _Kt&gt; auto count (const _Kt &amp;__x) const -&gt; decltype(_M_t._M_count_tr(__x)) Finds the number of elements with given key.</p><p>iterator find (const key_type &amp;__x) Tries to locate an element in a set. const_iterator find (const key_type &amp;__x) const Tries to locate an element in a set. template&lt;typename _Kt&gt; auto find (const _Kt &amp;__x) -&gt; decltype(iterator{_M_t._M_find_tr(__x)}) Tries to locate an element in a set. template&lt;typename _Kt&gt; auto find (const _Kt &amp;__x) const -&gt; decltype(const_iterator{_M_t._M_find_tr(__x)}) Tries to locate an element in a set.</p><p>iterator lower_bound (const key_type &amp;__x) Finds the beginning of a subsequence matching given key. const_iterator lower_bound (const key_type &amp;__x) const Finds the beginning of a subsequence matching given key. template&lt;typename _Kt&gt; auto lower_bound (const _Kt &amp;__x) -&gt; decltype(iterator(_M_t._M_lower_bound_tr(__x))) Finds the beginning of a subsequence matching given key. template&lt;typename _Kt&gt; auto lower_bound (const _Kt &amp;__x) const -&gt; decltype(iterator(_M_t._M_lower_bound_tr(__x))) Finds the beginning of a subsequence matching given key.</p><p>iterator upper_bound (const key_type &amp;__x) Finds the end of a subsequence matching given key. const_iterator upper_bound (const key_type &amp;__x) const Finds the end of a subsequence matching given key. template&lt;typename _Kt&gt; auto upper_bound (const _Kt &amp;__x) -&gt; decltype(iterator(_M_t._M_upper_bound_tr(__x))) Finds the end of a subsequence matching given key. template&lt;typename _Kt&gt; auto upper_bound (const _Kt &amp;__x) const -&gt; decltype(iterator(_M_t._M_upper_bound_tr(__x))) Finds the end of a subsequence matching given key.</p><p>std::pair&lt; iterator, iterator &gt; equal_range (const key_type &amp;__x) Finds a subsequence matching given key. std::pair&lt; const_iterator, const_iterator &gt; equal_range (const key_type &amp;__x) const Finds a subsequence matching given key. template&lt;typename _Kt&gt; auto equal_range (const _Kt &amp;__x) -&gt; decltype(pair&lt; iterator, iterator &gt;(_M_t._M_equal_range_tr(__x))) Finds a subsequence matching given key. template&lt;typename _Kt&gt; auto equal_range (const _Kt &amp;__x) const -&gt; decltype(pair&lt; iterator, iterator &gt;(_M_t._M_equal_range_tr(__x))) Finds a subsequence matching given key.</p><h3>Friends</h3><p>template&lt;typename _K1, typename _C1, typename _A1&gt; bool operator&lt; (const multiset&lt; _K1, _C1, _A1 &gt; &amp;, const multiset&lt; _K1, _C1, _A1 &gt; &amp;) template&lt;typename _K1, typename _C1, typename _A1&gt; bool operator== (const multiset&lt; _K1, _C1, _A1 &gt; &amp;, const multiset&lt; _K1, _C1, _A1 &gt; &amp;) template&lt;typename, typename&gt; struct std::_Rb_tree_merge_helper</p><h2>Detailed Description</h2> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt;</h3>
<p>class std::multiset&lt; _Key, _Compare, _Alloc &gt;&quot;A standard container made up of elements, which can be retrieved in logarithmic time.</p>

<p><b>Template Parameters</b></p>
<p><i>_Key</i> Type of key objects.
<br/>
<i>_Compare</i> Comparison function object type, defaults to less&lt;_Key&gt;.
<br/>
<i>_Alloc</i> Allocator type, defaults to allocator&lt;_Key&gt;.</p>
<p>Meets the requirements of a container, a reversible container, and an associative container (using equivalent keys). For a multiset&lt;Key&gt; the key_type and value_type are Key.</p>

<p>Multisets support bidirectional iterators.</p>

<p>The private tree data is declared exactly the same way for set and multiset; the distinction is made entirely in how the tree functions are called (*_unique versus *_equal, same as the standard).</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset () [default]</h3>
<p>Default constructor creates no elements.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (const _Compare &amp; __comp, const allocator_type &amp; __a = allocator_type()) [inline], [explicit]</h3>
<p>Creates a multiset with no elements.</p>
<p><b>Parameters</b></p>
<p><i>__comp</i> Comparator to use.
<br/>
<i>__a</i> An allocator object.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _InputIterator&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Builds a multiset from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p>Create a multiset consisting of copies of the elements from [first,last). This is linear in N if the range is already sorted, and NlogN otherwise (where N is distance(__first,__last)).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _InputIterator&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (_InputIterator __first, _InputIterator __last, const _Compare &amp; __comp, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a multiset from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__comp</i> A comparison functor.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a multiset consisting of copies of the elements from [__first,__last). This is linear in N if the range is already sorted, and NlogN otherwise (where N is distance(__first,__last)).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (const multiset&lt; _Key, _Compare, _Alloc &gt; &amp; ) [default]</h3>
<p>Multiset copy constructor. Whether the allocator is copied depends on the allocator traits.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (multiset&lt; _Key, _Compare, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Multiset move constructor. The newly-created multiset contains the exact contents of the moved instance. The moved instance is a valid, but unspecified multiset.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (<b>initializer_list</b>&lt; value_type &gt; __l, const _Compare &amp; __comp = _Compare(), const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a multiset from an initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.
<br/>
<i>__comp</i> A comparison functor.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a multiset consisting of copies of the elements from the list. This is linear in N if the list is already sorted, and NlogN otherwise (where N is <i>__l.size()</i>).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (const allocator_type &amp; __a) [inline], [explicit]</h3>
<p>Allocator-extended default constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (const multiset&lt; _Key, _Compare, _Alloc &gt; &amp; __m, const allocator_type &amp; __a) [inline]</h3>
<p>Allocator-extended copy constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (multiset&lt; _Key, _Compare, _Alloc &gt; &amp;&amp; __m, const allocator_type &amp; __a) [inline], [noexcept]</h3>
<p>Allocator-extended move constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (<b>initializer_list</b>&lt; value_type &gt; __l, const allocator_type &amp; __a) [inline]</h3>
<p>Allocator-extended initialier-list constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _InputIterator&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::multiset (_InputIterator __first, _InputIterator __last, const allocator_type &amp; __a) [inline]</h3>
<p>Allocator-extended range constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::~<b>multiset</b> () [default]</h3>
<p>The dtor only erases the elements, and note that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the multiset. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the multiset. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the multiset. Iteration is done in ascending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; void <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases all elements in a multiset. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::count (const _Kt &amp; __x) const-&gt;decltype(_M_t._M_count_tr(__x)) [inline]</h3>
<p>Finds the number of elements with given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of elements to be located.</p>
<p><b>Returns</b></p>
<p>Number of elements with specified key.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; size_type <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::count (const key_type &amp; __x) const [inline]</h3>
<p>Finds the number of elements with given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of elements to be located.</p>
<p><b>Returns</b></p>
<p>Number of elements with specified key.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; reverse_iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::crbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the multiset. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; reverse_iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::crend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the multiset. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename... _Args&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::emplace (_Args &amp;&amp;... __args) [inline]</h3>
<p>Builds and inserts an element into the multiset.</p>
<p><b>Parameters</b></p>
<p><i>__args</i> Arguments used to generate the element instance to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted element.</p>
<p>This function inserts an element into the multiset. Contrary to a std::set the multiset does not rely on unique keys and thus multiple copies of the same element can be inserted.</p>

<p>Insertion requires logarithmic time.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename... _Args&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::emplace_hint (const_iterator __pos, _Args &amp;&amp;... __args) [inline]</h3>
<p>Builds and inserts an element into the multiset.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> An iterator that serves as a hint as to where the element should be inserted.
<br/>
<i>__args</i> Arguments used to generate the element instance to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted element.</p>
<p>This function inserts an element into the multiset. Contrary to a std::set the multiset does not rely on unique keys and thus multiple copies of the same element can be inserted.</p>

<p>Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; bool <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the set is empty.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the multiset. Iteration is done in ascending order according to the keys.</p>
<p>Referenced by <b>std::multiset&lt; _Key, _Cmp, polymorphic_allocator&lt; _Key &gt; &gt;::extract()</b>.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::equal_range (const _Kt &amp; __x)-&gt;decltype(<b>pair</b>&lt; iterator, iterator &gt;(_M_t._M_equal_range_tr(__x))) [inline]</h3>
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

<p>This function probably only makes sense for multisets.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::equal_range (const _Kt &amp; __x) const-&gt;decltype(<b>pair</b>&lt; iterator, iterator &gt;(_M_t._M_equal_range_tr(__x))) [inline]</h3>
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

<p>This function probably only makes sense for multisets.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::pair</b>&lt; iterator, iterator &gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::equal_range (const key_type &amp; __x) [inline]</h3>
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

<p>This function probably only makes sense for multisets.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>std::pair</b>&lt; const_iterator, const_iterator &gt; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::equal_range (const key_type &amp; __x) const [inline]</h3>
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

<p>This function probably only makes sense for multisets.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; size_type <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::erase (const key_type &amp; __x) [inline]</h3>
<p>Erases elements according to the provided key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key of element to be erased.</p>
<p><b>Returns</b></p>
<p>The number of elements erased.</p>
<p>This function erases all elements located by the given key from a multiset. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; _GLIBCXX_ABI_TAG_CXX11 iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::erase (const_iterator __first, const_iterator __last) [inline]</h3>
<p>Erases a [first,last) range of elements from a multiset.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the start of the range to be erased.
<br/>
<i>__last</i> Iterator pointing to the end of the range to be erased.</p>
<p><b>Returns</b></p>
<p>The iterator <i>last</i>.</p>
<p>This function erases a sequence of elements from a multiset. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; _GLIBCXX_ABI_TAG_CXX11 iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::erase (const_iterator __position) [inline]</h3>
<p>Erases an element from a multiset.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator pointing to the element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element immediately following <i>position</i> prior to the element being erased. If no such element exists, end() is returned.</p>
<p>This function erases an element, pointed to by the given iterator, from a multiset. Note that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; node_type <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::extract (const key_type &amp; __x) [inline]</h3>
<p>Extract a node.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; node_type <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::extract (const_iterator __pos) [inline]</h3>
<p>Extract a node.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::find (const _Kt &amp; __x)-&gt;decltype(iterator{_M_t._M_find_tr(__x)}) [inline]</h3>
<p>Tries to locate an element in a set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::find (const _Kt &amp; __x) const-&gt;decltype(const_iterator{_M_t._M_find_tr(__x)}) [inline]</h3>
<p>Tries to locate an element in a set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::find (const key_type &amp; __x) [inline]</h3>
<p>Tries to locate an element in a set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; const_iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::find (const key_type &amp; __x) const [inline]</h3>
<p>Tries to locate an element in a set.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to sought-after element, or end() if not found.</p>
<p>This function takes a key and tries to locate the element with which the key matches. If successful the function returns an iterator pointing to the sought after element. If unsuccessful it returns the past-the-end ( end() ) iterator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; allocator_type <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Returns the memory allocation object.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _InputIterator&gt; void <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::insert (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>A template function that tries to insert a range of elements.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the start of the range to be inserted.
<br/>
<i>__last</i> Iterator pointing to the end of the range.</p>
<p>Complexity similar to that of the range constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::insert (const value_type &amp; __x) [inline]</h3>
<p>Inserts an element into the multiset.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Element to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted element.</p>
<p>This function inserts an element into the multiset. Contrary to a std::set the multiset does not rely on unique keys and thus multiple copies of the same element can be inserted.</p>

<p>Insertion requires logarithmic time.</p>
<p>Referenced by <b>std::multiset&lt; _Key, _Cmp, polymorphic_allocator&lt; _Key &gt; &gt;::insert()</b>.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::insert (const_iterator __hint, node_type &amp;&amp; __nh) [inline]</h3>
<p>Re-insert an extracted node.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::insert (const_iterator __position, const value_type &amp; __x) [inline]</h3>
<p>Inserts an element into the multiset.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator that serves as a hint as to where the element should be inserted.
<br/>
<i>__x</i> Element to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted element.</p>
<p>This function inserts an element into the multiset. Contrary to a std::set the multiset does not rely on unique keys and thus multiple copies of the same element can be inserted.</p>

<p>Note that the first parameter is only a hint and can potentially improve the performance of the insertion process. A bad hint would cause no gains in efficiency.</p>

<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/associative.html#containers.associative.insert_hints for more on <i>hinting</i>.</p>

<p>Insertion requires logarithmic time (if the hint is not taken).</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; void <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::insert (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Attempts to insert a list of elements into the multiset.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> A std::initializer_list&lt;value_type&gt; of elements to be inserted.</p>
<p>Complexity similar to that of the range constructor.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::insert (node_type &amp;&amp; __nh) [inline]</h3>
<p>Re-insert an extracted node.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; key_compare <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::key_comp () const [inline]</h3>
<p>Returns the comparison object.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::lower_bound (const _Kt &amp; __x)-&gt;decltype(iterator(_M_t._M_lower_bound_tr(__x))) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::lower_bound (const _Kt &amp; __x) const-&gt;decltype(iterator(_M_t._M_lower_bound_tr(__x))) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::lower_bound (const key_type &amp; __x) [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; const_iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::lower_bound (const key_type &amp; __x) const [inline]</h3>
<p>Finds the beginning of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to first element equal to or greater than key, or end().</p>
<p>This function returns the first element of a subsequence of elements that matches the given key. If unsuccessful it returns an iterator pointing to the first element that has a greater value than given key or end() if no such element exists.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; size_type <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the maximum size of the set.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>multiset</b> &amp; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::operator= (const <b>multiset</b>&lt; _Key, _Compare, _Alloc &gt; &amp; ) [default]</h3>
<p>Multiset assignment operator. Whether the allocator is copied depends on the allocator traits.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>multiset</b> &amp; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::operator= (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Multiset list assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.</p>
<p>This function fills a multiset with copies of the elements in the initializer list <i>__l</i>.</p>

<p>Note that the assignment completely changes the multiset and that the resulting multiset's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; <b>multiset</b> &amp; <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::operator= (<b>multiset</b>&lt; _Key, _Compare, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Move assignment operator.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; reverse_iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::rbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the multiset. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; reverse_iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::rend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the multiset. Iteration is done in descending order according to the keys.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; size_type <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the size of the set.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; void <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::swap (<b>multiset</b>&lt; _Key, _Compare, _Alloc &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Swaps data with another multiset.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A multiset of the same element and allocator types.</p>
<p>This exchanges the elements between two multisets in constant time. (It is only swapping a pointer, an integer, and an instance of the Compare type (which itself is often stateless and empty), so it should be quite fast.) Note that the global std::swap() function is specialized such that std::swap(s1,s2) will feed to this function.</p>

<p>Whether the allocators are swapped depends on the allocator traits.</p>
<p>Referenced by <b>std::swap()</b>.</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::upper_bound (const _Kt &amp; __x)-&gt;decltype(iterator(_M_t._M_upper_bound_tr(__x))) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; template&lt;typename _Kt&gt; auto <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::upper_bound (const _Kt &amp; __x) const-&gt;decltype(iterator(_M_t._M_upper_bound_tr(__x))) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::upper_bound (const key_type &amp; __x) [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; const_iterator <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::upper_bound (const key_type &amp; __x) const [inline]</h3>
<p>Finds the end of a subsequence matching given key.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Key to be located.</p>
<p><b>Returns</b></p>
<p>Iterator pointing to the first element greater than key, or end().</p> <h3>template&lt;typename _Key, typename _Compare = std::less&lt;_Key&gt;, typename _Alloc = std::allocator&lt;_Key&gt;&gt; value_compare <b>std::multiset</b>&lt; _Key, _Compare, _Alloc &gt;::value_comp () const [inline]</h3>
<p>Returns the comparison object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
