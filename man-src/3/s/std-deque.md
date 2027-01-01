---
title: "std::deque(3)"
name: "std-deque"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-deque/"
description: "std::deque< _Tp, _Alloc > – A standard container using fixed-size memory allocation and constant-time manipulation of elements at either end."
---

<p>std::deque&lt; _Tp, _Alloc &gt; – A standard container using fixed-size memory allocation and constant-time manipulation of elements at either end.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_deque.h&gt;</code></pre><p>Inherits std::_Deque_base&lt; _Tp, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef _Base::const_iterator const_iterator
typedef _Alloc_traits::const_pointer const_pointer
typedef _Alloc_traits::const_reference const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef ptrdiff_t difference_type
typedef _Base::iterator iterator
typedef _Alloc_traits::pointer pointer
typedef _Alloc_traits::reference reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>deque ()=default Creates a deque with no elements. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; deque (_InputIterator __first, _InputIterator __last, const allocator_type &amp;__a=allocator_type()) Builds a deque from a range. deque (const allocator_type &amp;__a) Creates a deque with no elements. deque (const deque &amp;__x) Deque copy constructor. deque (const deque &amp;__x, const allocator_type &amp;__a) Copy constructor with alternative allocator. deque (deque &amp;&amp;)=default Deque move constructor. deque (deque &amp;&amp;__x, const allocator_type &amp;__a) Move constructor with alternative allocator. deque (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a=allocator_type()) Builds a deque from an initializer list. deque (size_type __n, const allocator_type &amp;__a=allocator_type()) Creates a deque with default constructed elements. deque (size_type __n, const value_type &amp;__value, const allocator_type &amp;__a=allocator_type()) Creates a deque with copies of an exemplar element. ~deque () template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void assign (_InputIterator __first, _InputIterator __last) Assigns a range to a deque. void assign (initializer_list&lt; value_type &gt; __l) Assigns an initializer list to a deque. void assign (size_type __n, const value_type &amp;__val) Assigns a given value to a deque. reference at (size_type __n) Provides access to the data contained in the deque. const_reference at (size_type __n) const Provides access to the data contained in the deque. const_reference back () const noexcept reference back () noexcept const_iterator begin () const noexcept iterator begin () noexcept const_iterator cbegin () const noexcept const_iterator cend () const noexcept void clear () noexcept const_reverse_iterator crbegin () const noexcept const_reverse_iterator crend () const noexcept template&lt;typename... _Args&gt; iterator emplace (const_iterator __position, _Args &amp;&amp;... __args) Inserts an object in deque before specified iterator. template&lt;typename... _Args&gt; reference emplace_back (_Args &amp;&amp;... __args) template&lt;typename... _Args&gt; reference emplace_front (_Args &amp;&amp;... __args) bool empty () const noexcept const_iterator end () const noexcept iterator end () noexcept iterator erase (const_iterator __first, const_iterator __last) Remove a range of elements. iterator erase (const_iterator __position) Remove element at given position. const_reference front () const noexcept reference front () noexcept allocator_type get_allocator () const noexcept Get a copy of the memory allocation object. iterator insert (const_iterator __p, initializer_list&lt; value_type &gt; __l) Inserts an initializer list into the deque. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert (const_iterator __position, _InputIterator __first, _InputIterator __last) Inserts a range into the deque. iterator insert (const_iterator __position, const value_type &amp;__x) Inserts given value into deque before specified iterator. iterator insert (const_iterator __position, size_type __n, const value_type &amp;__x) Inserts a number of copies of given data into the deque. iterator insert (const_iterator __position, value_type &amp;&amp;__x) Inserts given rvalue into deque before specified iterator. size_type max_size () const noexcept deque &amp; operator= (const deque &amp;__x) Deque assignment operator. deque &amp; operator= (deque &amp;&amp;__x) noexcept(_Alloc_traits::_S_always_equal()) Deque move assignment operator. deque &amp; operator= (initializer_list&lt; value_type &gt; __l) Assigns an initializer list to a deque. const_reference operator[] (size_type __n) const noexcept Subscript access to the data contained in the deque. reference operator[] (size_type __n) noexcept Subscript access to the data contained in the deque. void pop_back () noexcept Removes last element. void pop_front () noexcept Removes first element. void push_back (const value_type &amp;__x) Add data to the end of the deque. void push_back (value_type &amp;&amp;__x) void push_front (const value_type &amp;__x) Add data to the front of the deque. void push_front (value_type &amp;&amp;__x) const_reverse_iterator rbegin () const noexcept reverse_iterator rbegin () noexcept const_reverse_iterator rend () const noexcept reverse_iterator rend () noexcept void resize (size_type __new_size) Resizes the deque to the specified number of elements. void resize (size_type __new_size, const value_type &amp;__x) Resizes the deque to the specified number of elements. void shrink_to_fit () noexcept size_type size () const noexcept void swap (deque &amp;__x) noexcept Swaps data with another deque.</p><h3>Protected Types</h3><pre><code>enum { _S_initial_map_size }
typedef __gnu_cxx::__alloc_traits&lt; _Map_alloc_type &gt; _Map_alloc_traits
typedef _Alloc_traits::template rebind&lt; _Ptr &gt;::other _Map_alloc_type
typedef _Alloc_traits::pointer _Ptr
typedef _Alloc_traits::const_pointer _Ptr_const</code></pre><h3>Protected Member Functions</h3><pre><code>template&lt;typename _ForwardIterator&gt; void _M_assign_aux (_ForwardIterator __first, _ForwardIterator __last, std::forward_iterator_tag)
template&lt;typename _InputIterator&gt; void _M_assign_aux (_InputIterator __first, _InputIterator __last, std::input_iterator_tag)
void _M_deallocate_map (_Map_pointer __p, size_t __n) noexcept
void _M_default_append (size_type __n)
void _M_default_initialize ()
template&lt;typename _Alloc1&gt; void _M_destroy_data (iterator __first, iterator __last, const _Alloc1 &amp;)
void _M_destroy_data (iterator __first, iterator __last, const std::allocator&lt; _Tp &gt; &amp;)
void _M_destroy_data_aux (iterator __first, iterator __last)
iterator _M_erase (iterator __first, iterator __last)
iterator _M_erase (iterator __pos)
void _M_erase_at_begin (iterator __pos)
void _M_erase_at_end (iterator __pos)
void _M_fill_assign (size_type __n, const value_type &amp;__val)
void _M_fill_initialize (const value_type &amp;__value)
Fills the deque with copies of value. void _M_fill_insert (iterator __pos, size_type __n, const value_type &amp;__x)
_Map_alloc_type _M_get_map_allocator () const noexcept
template&lt;typename... _Args&gt; iterator _M_insert_aux (iterator __pos, _Args &amp;&amp;... __args)
template&lt;typename _ForwardIterator&gt; void _M_insert_aux (iterator __pos, _ForwardIterator __first, _ForwardIterator __last, size_type __n)
void _M_insert_aux (iterator __pos, size_type __n, const value_type &amp;__x)
void _M_move_assign1 (deque &amp;&amp;__x, false_type)
void _M_move_assign1 (deque &amp;&amp;__x, true_type) noexcept
void _M_move_assign2 (deque &amp;&amp;__x, false_type)
void _M_move_assign2 (deque &amp;&amp;__x, true_type)
void _M_range_check (size_type __n) const
Safety check used only from at(). template&lt;typename _ForwardIterator&gt; void _M_range_insert_aux (iterator __pos, _ForwardIterator __first, _ForwardIterator __last, std::forward_iterator_tag)
template&lt;typename _InputIterator&gt; void _M_range_insert_aux (iterator __pos, _InputIterator __first, _InputIterator __last, std::input_iterator_tag)
template&lt;typename... _Args&gt; void _M_replace_map (_Args &amp;&amp;... __args)
bool _M_shrink_to_fit ()</code></pre><p>template&lt;typename _InputIterator&gt; void _M_range_initialize (_InputIterator __first, _InputIterator __last, std::input_iterator_tag) Fills the deque with whatever is in [first,last). template&lt;typename _ForwardIterator&gt; void _M_range_initialize (_ForwardIterator __first, _ForwardIterator __last, std::forward_iterator_tag) Fills the deque with whatever is in [first,last).</p><p>template&lt;typename... _Args&gt; void _M_push_back_aux (_Args &amp;&amp;... __args) Helper functions for push_* and pop_*. template&lt;typename... _Args&gt; void _M_push_front_aux (_Args &amp;&amp;... __args) Helper functions for push_* and pop_*. void _M_pop_back_aux () Helper functions for push_* and pop_*. void _M_pop_front_aux () Helper functions for push_* and pop_*.</p><p>iterator _M_reserve_elements_at_front (size_type __n) Memory-handling helpers for the previous internal insert functions. iterator _M_reserve_elements_at_back (size_type __n) Memory-handling helpers for the previous internal insert functions. void _M_new_elements_at_front (size_type __new_elements) Memory-handling helpers for the previous internal insert functions. void _M_new_elements_at_back (size_type __new_elements) Memory-handling helpers for the previous internal insert functions.</p><p>void _M_reserve_map_at_back (size_type __nodes_to_add=1) Memory-handling helpers for the major map. void _M_reserve_map_at_front (size_type __nodes_to_add=1) Memory-handling helpers for the major map. void _M_reallocate_map (size_type __nodes_to_add, bool __add_at_front) Memory-handling helpers for the major map.</p><h3>Static Protected Member Functions</h3><p>static size_t _S_check_init_len (size_t __n, const allocator_type &amp;__a) static size_type _S_max_size (const _Tp_alloc_type &amp;__a) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt;</h3>
<p>class std::deque&lt; _Tp, _Alloc &gt;&quot;A standard container using fixed-size memory allocation and constant-time manipulation of elements at either end.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type of element.
<br/>
<i>_Alloc</i> Allocator type, defaults to allocator&lt;_Tp&gt;.</p>
<p>Meets the requirements of a container, a reversible container, and a sequence, including the optional sequence requirements.</p>

<p>In previous HP/SGI versions of deque, there was an extra template parameter so users could control the node size. This extension turned out to violate the C++ standard (it can be detected using template template parameters), and it was removed.</p>

<p>Here's how a deque&lt;Tp&gt; manages memory. Each deque has 4 members:</p>

<ul> <li>Tp** _M_map</li> <li>size_t _M_map_size</li> <li>iterator _M_start, _M_finish</li>
</ul>
<p>map_size is at least 8. map is an array of map_size pointers-to-<i>nodes</i>. (The name map has nothing to do with the std::map class, and <b>nodes</b> should not be confused with std::list's usage of <i>node</i>.)</p>

<p>A <i>node</i> has no specific type name as such, but it is referred to as <i>node</i> in this file. It is a simple array-of-Tp. If Tp is very large, there will be one Tp element per node (i.e., an <i>array</i> of one). For non-huge Tp's, node size is inversely related to Tp size: the larger the Tp, the fewer Tp's will fit in a node. The goal here is to keep the total size of a node relatively small and constant over different Tp's, to improve allocator efficiency.</p>

<p>Not every pointer in the map array will point to a node. If the initial number of elements in the deque is small, the /middle/ map pointers will be valid, and the ones at the edges will be unused. This same situation will arise as the map grows: available map pointers, if any, will be on the ends. As new nodes are created, only a subset of the map's pointers need to be copied <i>outward</i>.</p>

<p>Class invariants:</p>
<dl> 
<dt>•</dt> 
<dd>For any nonsingular iterator i:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>i.node points to a member of the map array. (Yes, you read that correctly: i.node does not actually point to a node.) The member of the map array is what actually points to the node.</dd> 
<dt> •</dt> 
<dd>i.first == *(i.node) (This points to the node (first Tp element).)</dd> 
<dt> •</dt> 
<dd>i.last == i.first + node_size</dd> 
<dt> •</dt> 
<dd>i.cur is a pointer in the range [i.first, i.last). NOTE: the implication of this is that i.cur is always a dereferenceable pointer, even if i is a past-the-end iterator.</dd>
</dl>
<ul> <li>Start and Finish are always nonsingular iterators. NOTE: this means that an empty deque must have one node, a deque with &lt;N elements (where N is the node buffer size) must have one node, a deque with N through (2N-1) elements must have two nodes, etc.</li> <li>For every node other than start.node and finish.node, every element in the node is an initialized object. If start.node == finish.node, then [start.cur, finish.cur) are initialized objects, and the elements outside that range are uninitialized storage. Otherwise, [start.cur, start.last) and [finish.first, finish.cur) are initialized objects, and [start.first, start.cur) and [finish.cur, finish.last) are uninitialized storage.</li> <li>[map, map + map_size) is a valid, non-empty range.</li> <li>[start.node, finish.node] is a valid range contained within [map, map + map_size).</li> <li>A pointer in the range [map, map + map_size) points to an allocated node if and only if the pointer is in the range [start.node, finish.node].  </li>
</ul>
<p>Here's the magic: nothing in deque is <b>aware</b> of the discontiguous storage!</p>

<p>The memory setup and layout occurs in the parent, _Base, and the iterator class is entirely responsible for <i>leaping</i> from one node to the next. All the implementation routines for deque itself work only through the start and finish iterators. This keeps the routines simple and sane, and we can use other standard algorithms as well.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque () [default]</h3>
<p>Creates a deque with no elements.</p>
<p>Referenced by <b>insert()</b>, and <b>operator=()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (const allocator_type &amp; __a) [inline], [explicit]</h3>
<p>Creates a deque with no elements.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator object.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (size_type __n, const allocator_type &amp; __a = allocator_type()) [inline], [explicit]</h3>
<p>Creates a deque with default constructed elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of elements to initially create.
<br/>
<i>__a</i> An allocator.</p>
<p>This constructor fills the deque with <i>n</i> default constructed elements.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (size_type __n, const value_type &amp; __value, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Creates a deque with copies of an exemplar element.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of elements to initially create.
<br/>
<i>__value</i> An element to copy.
<br/>
<i>__a</i> An allocator.</p>
<p>This constructor fills the deque with <i>__n</i> copies of <i>__value</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (const deque&lt; _Tp, _Alloc &gt; &amp; __x) [inline]</h3>
<p>Deque copy constructor.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A deque of identical element and allocator types.</p>
<p>The newly-created deque uses a copy of the allocator object used by <i>__x</i> (unless the allocator traits dictate a different object).</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (deque&lt; _Tp, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>Deque move constructor. The newly-created deque contains the exact contents of the moved instance. The contents of the moved instance are a valid, but unspecified deque.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (const deque&lt; _Tp, _Alloc &gt; &amp; __x, const allocator_type &amp; __a) [inline]</h3>
<p>Copy constructor with alternative allocator.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (deque&lt; _Tp, _Alloc &gt; &amp;&amp; __x, const allocator_type &amp; __a) [inline]</h3>
<p>Move constructor with alternative allocator.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (<b>initializer_list</b>&lt; value_type &gt; __l, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a deque from an initializer list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a deque consisting of copies of the elements in the initializer_list <i>__l</i>.</p>

<p>This will call the element type's copy constructor N times (where N is __l.size()) and do no memory reallocation.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::deque (_InputIterator __first, _InputIterator __last, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a deque from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a deque consisting of copies of the elements from [__first, __last).</p>

<p>If the iterators are forward, bidirectional, or random-access, then this will call the elements' copy constructor N times (where N is distance(__first,__last)) and do no memory reallocation. But if only input iterators are used, then this will do at most 2N calls to the copy constructor, and logN memory reallocations.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::~<b>deque</b> () [inline]</h3>
<p>The dtor only erases the elements, and note that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc&gt; void deque::_M_fill_initialize (const value_type &amp; __value) [protected]</h3>
<p>Fills the deque with copies of value.</p>
<p><b>Parameters</b></p>
<p><i>__value</i> Initial value.</p>
<p><b>Returns</b></p>
<p>Nothing.</p>
<p><b>Precondition</b></p>
<p>_M_start and _M_finish have already been initialized, but none of the deque's elements have yet been constructed.</p>
<p>This function is called only when the user provides an explicit size (with or without an explicit exemplar value).</p>
<p>References <b>std::_Destroy()</b>.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::deque()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void deque::_M_new_elements_at_back (size_type __new_elements) [protected]</h3>
<p>Memory-handling helpers for the previous internal insert functions.</p>
<p>References <b>_M_reserve_map_at_back()</b>, <b>max_size()</b>, and <b>std::size()</b>.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::_M_reserve_elements_at_back()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void deque::_M_new_elements_at_front (size_type __new_elements) [protected]</h3>
<p>Memory-handling helpers for the previous internal insert functions.</p>
<p>References <b>_M_reserve_map_at_front()</b>, <b>max_size()</b>, and <b>std::size()</b>.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::_M_reserve_elements_at_front()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void deque::_M_pop_back_aux () [protected]</h3>
<p>Helper functions for push_* and pop_*.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::pop_back()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void deque::_M_pop_front_aux () [protected]</h3>
<p>Helper functions for push_* and pop_*.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::pop_front()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename... _Args&gt; void deque::_M_push_back_aux (_Args &amp;&amp;... __args) [protected]</h3>
<p>Helper functions for push_* and pop_*.</p>
<p>References <b>_M_reserve_map_at_back()</b>, <b>std::forward()</b>, <b>max_size()</b>, and <b>std::size()</b>.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::push_back()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename... _Args&gt; void deque::_M_push_front_aux (_Args &amp;&amp;... __args) [protected]</h3>
<p>Helper functions for push_* and pop_*.</p>
<p>References <b>_M_reserve_map_at_front()</b>, <b>std::forward()</b>, <b>max_size()</b>, and <b>std::size()</b>.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::push_front()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::_M_range_check (size_type __n) const [inline], [protected]</h3>
<p>Safety check used only from at().</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::at()</b>, and <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::at()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _ForwardIterator&gt; void deque::_M_range_initialize (_ForwardIterator __first, _ForwardIterator __last, <b>std::forward_iterator_tag</b> ) [protected]</h3>
<p>Fills the deque with whatever is in [first,last).</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p><b>Returns</b></p>
<p>Nothing.</p>
<p>If the iterators are actually forward iterators (or better), then the memory layout can be done all at once. Else we move forward using push_back on each value from the iterator.</p>
<p>References <b>std::_Destroy()</b>, <b>std::advance()</b>, and <b>std::distance()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _InputIterator&gt; void deque::_M_range_initialize (_InputIterator __first, _InputIterator __last, <b>std::input_iterator_tag</b> ) [protected]</h3>
<p>Fills the deque with whatever is in [first,last).</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p><b>Returns</b></p>
<p>Nothing.</p>
<p>If the iterators are actually forward iterators (or better), then the memory layout can be done all at once. Else we move forward using push_back on each value from the iterator.</p>
<p>References <b>clear()</b>, and <b>push_back()</b>.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::deque()</b>, and <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::deque()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void deque::_M_reallocate_map (size_type __nodes_to_add, bool __add_at_front) [protected]</h3>
<p>Memory-handling helpers for the major map. Makes sure the _M_map has space for new nodes. Does not actually add the nodes. Can invalidate _M_map pointers. (And consequently, deque iterators.)</p>
<p>References <b>std::max()</b>.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::_M_reserve_map_at_back()</b>, and <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::_M_reserve_map_at_front()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::_M_reserve_elements_at_back (size_type __n) [inline], [protected]</h3>
<p>Memory-handling helpers for the previous internal insert functions.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::_M_reserve_elements_at_front (size_type __n) [inline], [protected]</h3>
<p>Memory-handling helpers for the previous internal insert functions.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::_M_reserve_map_at_back (size_type __nodes_to_add = 1) [inline], [protected]</h3>
<p>Memory-handling helpers for the major map. Makes sure the _M_map has space for new nodes. Does not actually add the nodes. Can invalidate _M_map pointers. (And consequently, deque iterators.)</p>
<p>Referenced by <b>_M_new_elements_at_back()</b>, and <b>_M_push_back_aux()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::_M_reserve_map_at_front (size_type __nodes_to_add = 1) [inline], [protected]</h3>
<p>Memory-handling helpers for the major map. Makes sure the _M_map has space for new nodes. Does not actually add the nodes. Can invalidate _M_map pointers. (And consequently, deque iterators.)</p>
<p>Referenced by <b>_M_new_elements_at_front()</b>, and <b>_M_push_front_aux()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::assign (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Assigns a range to a deque.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p>This function fills a deque with copies of the elements in the range [__first,__last).</p>

<p>Note that the assignment completely changes the deque and that the resulting deque's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::assign (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Assigns an initializer list to a deque.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.</p>
<p>This function fills a deque with copies of the elements in the initializer_list <i>__l</i>.</p>

<p>Note that the assignment completely changes the deque and that the resulting deque's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::assign (size_type __n, const value_type &amp; __val) [inline]</h3>
<p>Assigns a given value to a deque.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of elements to be assigned.
<br/>
<i>__val</i> Value to be assigned.</p>
<p>This function fills a deque with <i>n</i> copies of the given value. Note that the assignment completely changes the deque and that the resulting deque's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::deque</b>&lt; _Tp, _Alloc &gt;::at (size_type __n) [inline]</h3>
<p>Provides access to the data contained in the deque.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the element for which data should be accessed.</p>
<p><b>Returns</b></p>
<p>Read/write reference to data.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the deque. The function throws out_of_range if the check fails.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::deque</b>&lt; _Tp, _Alloc &gt;::at (size_type __n) const [inline]</h3>
<p>Provides access to the data contained in the deque.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the element for which data should be accessed.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) reference to data.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the deque. The function throws out_of_range if the check fails.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::deque</b>&lt; _Tp, _Alloc &gt;::back () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the last element of the deque.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::deque</b>&lt; _Tp, _Alloc &gt;::back () [inline], [noexcept]</h3>
<p>Returns a read/write reference to the data at the last element of the deque.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the deque. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::begin () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points to the first element in the deque. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::deque()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::deque()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::~deque()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::clear()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::front()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::front()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, <b>std::operator&lt;()</b>, <b>operator=()</b>, and <b>std::operator==()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the deque. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, and <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the deque. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases all the elements. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>Referenced by <b>_M_range_initialize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::crbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the deque. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::crend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first element in the deque. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename... _Args&gt; <b>deque</b>&lt; _Tp, _Alloc &gt;::iterator deque::emplace (const_iterator __position, _Args &amp;&amp;... __args)</h3>
<p>Inserts an object in deque before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the deque.
<br/>
<i>__args</i> Arguments.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert an object of type T constructed with T(std::forward&lt;Args&gt;(args)...) before the specified location.</p>
<p>References <b>std::forward()</b>.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; bool <b>std::deque</b>&lt; _Tp, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the deque is empty. (Thus begin() would equal end().)</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the deque. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::end () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points one past the last element in the deque. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::deque()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::deque()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::~deque()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::back()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::back()</b>, <b>std::operator&lt;()</b>, <b>operator=()</b>, and <b>std::operator==()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::erase (const_iterator __first, const_iterator __last) [inline]</h3>
<p>Remove a range of elements.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the first element to be erased.
<br/>
<i>__last</i> Iterator pointing to one past the last element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element pointed to by <i>last</i> prior to erasing (or end()).</p>
<p>This function will erase the elements in the range [__first,__last) and shorten the deque accordingly.</p>

<p>The user is cautioned that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::erase (const_iterator __position) [inline]</h3>
<p>Remove element at given position.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Iterator pointing to element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the next element (or end()).</p>
<p>This function will erase the element at the given position and thus shorten the deque by one.</p>

<p>The user is cautioned that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::deque</b>&lt; _Tp, _Alloc &gt;::front () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the deque.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::deque</b>&lt; _Tp, _Alloc &gt;::front () [inline], [noexcept]</h3>
<p>Returns a read/write reference to the data at the first element of the deque.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; allocator_type <b>std::deque</b>&lt; _Tp, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Get a copy of the memory allocation object.</p>
<p>Referenced by <b>operator=()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __p, <b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Inserts an initializer list into the deque.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> An iterator into the deque.
<br/>
<i>__l</i> An initializer_list.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert copies of the data in the initializer_list <i>__l</i> into the deque before the location specified by <i>__p</i>. This is known as <i>list insert</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __position, _InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Inserts a range into the deque.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the deque.
<br/>
<i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert copies of the data in the range [__first,__last) into the deque before the location specified by <i>__position</i>. This is known as <i>range insert</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>deque</b>&lt; _Tp, _Alloc &gt;::iterator deque::insert (const_iterator __position, const value_type &amp; __x)</h3>
<p>Inserts given value into deque before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the deque.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a copy of the given value before the specified location.</p>
<p>References <b>deque()</b>, <b>insert()</b>, <b>push_back()</b>, and <b>push_front()</b>.</p>
<p>Referenced by <b>insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __position, size_type __n, const value_type &amp; __x) [inline]</h3>
<p>Inserts a number of copies of given data into the deque.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the deque.
<br/>
<i>__n</i> Number of elements to be inserted.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a specified number of copies of the given data before the location specified by <i>__position</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __position, value_type &amp;&amp; __x) [inline]</h3>
<p>Inserts given rvalue into deque before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the deque.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a copy of the given rvalue before the specified location.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; size_type <b>std::deque</b>&lt; _Tp, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the size() of the largest possible deque.</p>
<p>Referenced by <b>_M_new_elements_at_back()</b>, <b>_M_new_elements_at_front()</b>, <b>_M_push_back_aux()</b>, and <b>_M_push_front_aux()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>deque</b>&lt; _Tp, _Alloc &gt; &amp; deque::operator= (const <b>deque</b>&lt; _Tp, _Alloc &gt; &amp; __x)</h3>
<p>Deque assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A deque of identical element and allocator types.</p>
<p>All the elements of <i>x</i> are copied.</p>

<p>The newly-created deque uses a copy of the allocator object used by <i>__x</i> (unless the allocator traits dictate a different object).</p>
<p>References <b>deque()</b>, <b>begin()</b>, <b>end()</b>, <b>get_allocator()</b>, <b>size()</b>, and <b>std::size()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>deque</b> &amp; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::operator= (<b>deque</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __x) [inline], [noexcept]</h3>
<p>Deque move assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A deque of identical element and allocator types.</p>
<p>The contents of <i>__x</i> are moved into this deque (without copying, if the allocators permit it). <i>__x</i> is a valid, but unspecified deque.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>deque</b> &amp; <b>std::deque</b>&lt; _Tp, _Alloc &gt;::operator= (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Assigns an initializer list to a deque.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.</p>
<p>This function fills a deque with copies of the elements in the initializer_list <i>__l</i>.</p>

<p>Note that the assignment completely changes the deque and that the resulting deque's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::deque</b>&lt; _Tp, _Alloc &gt;::operator[] (size_type __n) const [inline], [noexcept]</h3>
<p>Subscript access to the data contained in the deque.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the element for which data should be accessed.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) reference to data.</p>
<p>This operator allows for easy, array-style, data access. Note that data access with this operator is unchecked and out_of_range lookups are not defined. (For checked lookups see at().)</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::deque</b>&lt; _Tp, _Alloc &gt;::operator[] (size_type __n) [inline], [noexcept]</h3>
<p>Subscript access to the data contained in the deque.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the element for which data should be accessed.</p>
<p><b>Returns</b></p>
<p>Read/write reference to data.</p>
<p>This operator allows for easy, array-style, data access. Note that data access with this operator is unchecked and out_of_range lookups are not defined. (For checked lookups see at().)</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::pop_back () [inline], [noexcept]</h3>
<p>Removes last element. This is a typical stack operation. It shrinks the deque by one.</p>

<p>Note that no data is returned, and if the last element's data is needed, it should be retrieved before pop_back() is called.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::pop_front () [inline], [noexcept]</h3>
<p>Removes first element. This is a typical stack operation. It shrinks the deque by one.</p>

<p>Note that no data is returned, and if the first element's data is needed, it should be retrieved before pop_front() is called.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::push_back (const value_type &amp; __x) [inline]</h3>
<p>Add data to the end of the deque.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Data to be added.</p>
<p>This is a typical stack operation. The function creates an element at the end of the deque and assigns the given data to it. Due to the nature of a deque this operation can be done in constant time.</p>
<p>Referenced by <b>_M_range_initialize()</b>, and <b>insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::push_front (const value_type &amp; __x) [inline]</h3>
<p>Add data to the front of the deque.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Data to be added.</p>
<p>This is a typical stack operation. The function creates an element at the front of the deque and assigns the given data to it. Due to the nature of a deque this operation can be done in constant time.</p>
<p>Referenced by <b>insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::rbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the deque. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reverse_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::rbegin () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to the last element in the deque. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::rend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first element in the deque. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reverse_iterator <b>std::deque</b>&lt; _Tp, _Alloc &gt;::rend () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to one before the first element in the deque. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::resize (size_type __new_size) [inline]</h3>
<p>Resizes the deque to the specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__new_size</i> Number of elements the deque should contain.</p>
<p>This function will resize the deque to the specified number of elements. If the number is smaller than the deque's current size the deque is truncated, otherwise default constructed elements are appended.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::resize (size_type __new_size, const value_type &amp; __x) [inline]</h3>
<p>Resizes the deque to the specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__new_size</i> Number of elements the deque should contain.
<br/>
<i>__x</i> Data with which new elements should be populated.</p>
<p>This function will resize the deque to the specified number of elements. If the number is smaller than the deque's current size the deque is truncated, otherwise the deque is extended and new elements are populated with given data.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::shrink_to_fit () [inline], [noexcept]</h3>
<p>A non-binding request to reduce memory use.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; size_type <b>std::deque</b>&lt; _Tp, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the number of elements in the deque.</p>
<p>Referenced by <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::_M_range_check()</b>, <b>operator=()</b>, <b>std::operator==()</b>, <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::resize()</b>, and <b>std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::resize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::deque</b>&lt; _Tp, _Alloc &gt;::swap (<b>deque</b>&lt; _Tp, _Alloc &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Swaps data with another deque.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A deque of the same element and allocator types.</p>
<p>This exchanges the elements between two deques in constant time. (Four pointers, so it should be quite fast.) Note that the global std::swap() function is specialized such that std::swap(d1,d2) will feed to this function.</p>

<p>Whether the allocators are swapped depends on the allocator traits.</p>
<p>Referenced by <b>std::swap()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
