---
title: "std::list(3)"
name: "std-list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-list/"
description: "std::list< _Tp, _Alloc > – A standard container with linear time access to elements, and fixed time insertion/deletion at any point in the sequence."
---

<p>std::list&lt; _Tp, _Alloc &gt; – A standard container with linear time access to elements, and fixed time insertion/deletion at any point in the sequence.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_list.h&gt;</code></pre><p>Inherits std::_List_base&lt; _Tp, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef _List_const_iterator&lt; _Tp &gt; const_iterator
typedef _Tp_alloc_traits::const_pointer const_pointer
typedef _Tp_alloc_traits::const_reference const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef ptrdiff_t difference_type
typedef _List_iterator&lt; _Tp &gt; iterator
typedef _Tp_alloc_traits::pointer pointer
typedef _Tp_alloc_traits::reference reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>list ()=default Creates a list with no elements. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; list (_InputIterator __first, _InputIterator __last, const allocator_type &amp;__a=allocator_type()) Builds a list from a range. list (const allocator_type &amp;__a) noexcept Creates a list with no elements. list (const list &amp;__x) List copy constructor. list (const list &amp;__x, const allocator_type &amp;__a) list (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a=allocator_type()) Builds a list from an initializer_list. list (list &amp;&amp;)=default List move constructor. list (list &amp;&amp;__x, const allocator_type &amp;__a) noexcept(_Node_alloc_traits::_S_always_equal()) list (size_type __n, const allocator_type &amp;__a=allocator_type()) Creates a list with default constructed elements. list (size_type __n, const value_type &amp;__value, const allocator_type &amp;__a=allocator_type()) Creates a list with copies of an exemplar element. ~list ()=default template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void assign (_InputIterator __first, _InputIterator __last) Assigns a range to a list. void assign (initializer_list&lt; value_type &gt; __l) Assigns an initializer_list to a list. void assign (size_type __n, const value_type &amp;__val) Assigns a given value to a list. const_reference back () const noexcept reference back () noexcept const_iterator begin () const noexcept iterator begin () noexcept const_iterator cbegin () const noexcept const_iterator cend () const noexcept void clear () noexcept const_reverse_iterator crbegin () const noexcept const_reverse_iterator crend () const noexcept template&lt;typename... _Args&gt; iterator emplace (const_iterator __position, _Args &amp;&amp;... __args) Constructs object in list before specified iterator. template&lt;typename... _Args&gt; reference emplace_back (_Args &amp;&amp;... __args) template&lt;typename... _Args&gt; reference emplace_front (_Args &amp;&amp;... __args) bool empty () const noexcept const_iterator end () const noexcept iterator end () noexcept iterator erase (const_iterator __first, const_iterator __last) noexcept Remove a range of elements. iterator erase (const_iterator __position) noexcept Remove element at given position. const_reference front () const noexcept reference front () noexcept allocator_type get_allocator () const noexcept Get a copy of the memory allocation object. iterator insert (const_iterator __p, initializer_list&lt; value_type &gt; __l) Inserts the contents of an initializer_list into list before specified const_iterator. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert (const_iterator __position, _InputIterator __first, _InputIterator __last) Inserts a range into the list. iterator insert (const_iterator __position, const value_type &amp;__x) Inserts given value into list before specified iterator. iterator insert (const_iterator __position, size_type __n, const value_type &amp;__x) Inserts a number of copies of given data into the list. iterator insert (const_iterator __position, value_type &amp;&amp;__x) Inserts given rvalue into list before specified iterator. size_type max_size () const noexcept void merge (list &amp;&amp;__x) Merge sorted lists. template&lt;typename _StrictWeakOrdering&gt; void merge (list &amp;&amp;__x, _StrictWeakOrdering __comp) Merge sorted lists according to comparison function. void merge (list &amp;__x) template&lt;typename _StrictWeakOrdering&gt; void merge (list &amp;__x, _StrictWeakOrdering __comp) list &amp; operator= (const list &amp;__x) List assignment operator. list &amp; operator= (initializer_list&lt; value_type &gt; __l) List initializer list assignment operator. list &amp; operator= (list &amp;&amp;__x) noexcept(_Node_alloc_traits::_S_nothrow_move()) List move assignment operator. void pop_back () noexcept Removes last element. void pop_front () noexcept Removes first element. void push_back (const value_type &amp;__x) Add data to the end of the list. void push_back (value_type &amp;&amp;__x) void push_front (const value_type &amp;__x) Add data to the front of the list. void push_front (value_type &amp;&amp;__x) const_reverse_iterator rbegin () const noexcept reverse_iterator rbegin () noexcept __remove_return_type remove (const _Tp &amp;__value) Remove all elements equal to value. template&lt;typename _Predicate&gt; __remove_return_type remove_if (_Predicate) Remove all elements satisfying a predicate. const_reverse_iterator rend () const noexcept reverse_iterator rend () noexcept void resize (size_type __new_size) Resizes the list to the specified number of elements. void resize (size_type __new_size, const value_type &amp;__x) Resizes the list to the specified number of elements. void reverse () noexcept Reverse the elements in list. size_type size () const noexcept void sort () Sort the elements. template&lt;typename _StrictWeakOrdering&gt; void sort (_StrictWeakOrdering) Sort the elements according to comparison function. void splice (const_iterator __position, list &amp;&amp;__x) noexcept Insert contents of another list. void splice (const_iterator __position, list &amp;&amp;__x, const_iterator __first, const_iterator __last) noexcept Insert range from another list. void splice (const_iterator __position, list &amp;&amp;__x, const_iterator __i) noexcept Insert element from another list. void splice (const_iterator __position, list &amp;__x) noexcept void splice (const_iterator __position, list &amp;__x, const_iterator __first, const_iterator __last) noexcept Insert range from another list. void splice (const_iterator __position, list &amp;__x, const_iterator __i) noexcept Insert element from another list. void swap (list &amp;__x) noexcept Swaps data with another list. __remove_return_type unique () Remove consecutive duplicate elements. template&lt;typename _BinaryPredicate&gt; __remove_return_type unique (_BinaryPredicate) Remove consecutive elements satisfying a predicate.</p><h3>Protected Types</h3><pre><code>typedef _List_node&lt; _Tp &gt; _Node</code></pre><h3>Protected Member Functions</h3><pre><code>template&lt;typename _InputIterator&gt; void _M_assign_dispatch (_InputIterator __first, _InputIterator __last, __false_type)
template&lt;typename _Integer&gt; void _M_assign_dispatch (_Integer __n, _Integer __val, __true_type)
void _M_check_equal_allocators (list &amp;__x) noexcept
void _M_clear () noexcept
template&lt;typename... _Args&gt; _Node * _M_create_node (_Args &amp;&amp;... __args)
void _M_dec_size (size_t)
void _M_default_append (size_type __n)
void _M_default_initialize (size_type __n)
size_t _M_distance (const void *, const void *) const
void _M_erase (iterator __position) noexcept
void _M_fill_assign (size_type __n, const value_type &amp;__val)
void _M_fill_initialize (size_type __n, const value_type &amp;__x)
_Node_alloc_traits::pointer _M_get_node ()
const _Node_alloc_type &amp; _M_get_Node_allocator () const noexcept
_Node_alloc_type &amp; _M_get_Node_allocator () noexcept
size_t _M_get_size () const
void _M_inc_size (size_t)
void _M_init () noexcept
template&lt;typename _InputIterator&gt; void _M_initialize_dispatch (_InputIterator __first, _InputIterator __last, __false_type)
template&lt;typename _Integer&gt; void _M_initialize_dispatch (_Integer __n, _Integer __x, __true_type)
template&lt;typename... _Args&gt; void _M_insert (iterator __position, _Args &amp;&amp;... __args)
void _M_move_assign (list &amp;&amp;__x, false_type)
void _M_move_assign (list &amp;&amp;__x, true_type) noexcept
void _M_move_nodes (_List_base &amp;&amp;__x)
size_t _M_node_count () const
void _M_put_node (typename _Node_alloc_traits::pointer __p) noexcept
const_iterator _M_resize_pos (size_type &amp;__new_size) const
void _M_set_size (size_t)
void _M_transfer (iterator __position, iterator __first, iterator __last)</code></pre><h3>Static Protected Member Functions</h3><pre><code>static size_t _S_distance (const __detail::_List_node_base *__first, const __detail::_List_node_base *__last)
static size_t _S_distance (const_iterator, const_iterator)</code></pre><h3>Protected Attributes</h3><p>_List_impl _M_impl</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt;</h3>
<p>class std::list&lt; _Tp, _Alloc &gt;&quot;A standard container with linear time access to elements, and fixed time insertion/deletion at any point in the sequence.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type of element.
<br/>
<i>_Alloc</i> Allocator type, defaults to allocator&lt;_Tp&gt;.</p>
<p>Meets the requirements of a container, a reversible container, and a sequence, including the optional sequence requirements with the exception of at and operator[].</p>

<p>This is a <i>doubly</i> <i>linked</i> list. Traversal up and down the list requires linear time, but adding and removing elements (or <i>nodes</i>) is done in constant time, regardless of where the change takes place. Unlike std::vector and std::deque, random-access iterators are not provided, so subscripting ( [] ) access is not allowed. For algorithms which only need sequential access, this lack makes no difference.</p>

<p>Also unlike the other standard containers, std::list provides specialized algorithms unique to linked lists, such as splicing, sorting, and in-place reversal.</p>

<p>A couple points on memory allocation for list&lt;Tp&gt;:</p>

<p>First, we never actually allocate a Tp, we allocate List_node&lt;Tp&gt;'s and trust [20.1.5]/4 to DTRT. This is to ensure that after elements from list&lt;X,Alloc1&gt; are spliced into list&lt;X,Alloc2&gt;, destroying the memory of the second list is a valid operation, i.e., Alloc1 giveth and Alloc2 taketh away.</p>

<p>Second, a list conceptually represented as</p>

<pre>A &lt;---&gt; B &lt;---&gt; C &lt;---&gt; D
</pre>
<p> <br/> is actually circular; a link exists between A and D. The list class holds (as its only data member) a private list::iterator pointing to <i>D</i>, not to <i>A!</i> To get to the head of the list, we start at the tail and move forward by one. When this member iterator's next/previous pointers refer to itself, the list is empty.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::list () [default]</h3>
<p>Creates a list with no elements.</p>
<p>Referenced by <b>erase()</b>, <b>insert()</b>, <b>insert()</b>, <b>insert()</b>, <b>merge()</b>, <b>merge()</b>, <b>operator=()</b>, <b>remove()</b>, <b>remove_if()</b>, <b>sort()</b>, <b>sort()</b>, <b>unique()</b>, and <b>unique()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::list (const allocator_type &amp; __a) [inline], [explicit], [noexcept]</h3>
<p>Creates a list with no elements.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator object.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::list (size_type __n, const allocator_type &amp; __a = allocator_type()) [inline], [explicit]</h3>
<p>Creates a list with default constructed elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of elements to initially create.
<br/>
<i>__a</i> An allocator object.</p>
<p>This constructor fills the list with <i>__n</i> default constructed elements.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::list (size_type __n, const value_type &amp; __value, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Creates a list with copies of an exemplar element.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of elements to initially create.
<br/>
<i>__value</i> An element to copy.
<br/>
<i>__a</i> An allocator object.</p>
<p>This constructor fills the list with <i>__n</i> copies of <i>__value</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::list (const list&lt; _Tp, _Alloc &gt; &amp; __x) [inline]</h3>
<p>List copy constructor.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A list of identical element and allocator types.</p>
<p>The newly-created list uses a copy of the allocation object used by <i>__x</i> (unless the allocator traits dictate a different object).</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::list (list&lt; _Tp, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>List move constructor. The newly-created list contains the exact contents of the moved instance. The contents of the moved instance are a valid, but unspecified list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::list (<b>initializer_list</b>&lt; value_type &gt; __l, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a list from an initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list of value_type.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a list consisting of copies of the elements in the initializer_list <i>__l</i>. This is linear in __l.size().</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::list (_InputIterator __first, _InputIterator __last, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a list from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__a</i> An allocator object.</p>
<p>Create a list consisting of copies of the elements from [<i>__first</i>,<i>__last</i>). This is linear in N (where N is distance(<i>__first</i>,<i>__last</i>)).</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::list</b>&lt; _Tp, _Alloc &gt;::~<b>list</b> () [default]</h3>
<p>No explicit dtor needed as the _Base dtor takes care of things. The _Base dtor only erases the elements, and note that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename... _Args&gt; _Node * <b>std::list</b>&lt; _Tp, _Alloc &gt;::_M_create_node (_Args &amp;&amp;... __args) [inline], [protected]</h3>
<p><b>Parameters</b></p>
<p><i>__args</i> An instance of user data.</p>
<p>Allocates space for a new node and constructs a copy of <i>__args</i> in it.</p>
<p>Referenced by <b>emplace()</b>, and <b>insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::assign (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Assigns a range to a list.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p>This function fills a list with copies of the elements in the range [<i>__first</i>,<i>__last</i>).</p>

<p>Note that the assignment completely changes the list and that the resulting list's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::assign (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Assigns an initializer_list to a list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list of value_type.</p>
<p>Replace the contents of the list with copies of the elements in the initializer_list <i>__l</i>. This is linear in __l.size().</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::assign (size_type __n, const value_type &amp; __val) [inline]</h3>
<p>Assigns a given value to a list.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of elements to be assigned.
<br/>
<i>__val</i> Value to be assigned.</p>
<p>This function fills a list with <i>__n</i> copies of the given value. Note that the assignment completely changes the list and that the resulting list's size is the same as the number of elements assigned.</p>
<p>Referenced by <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::operator=()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::list</b>&lt; _Tp, _Alloc &gt;::back () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the last element of the list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::list</b>&lt; _Tp, _Alloc &gt;::back () [inline], [noexcept]</h3>
<p>Returns a read/write reference to the data at the last element of the list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the list. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::begin () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points to the first element in the list. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::list()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::crend()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::front()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::front()</b>, <b>insert()</b>, <b>insert()</b>, <b>merge()</b>, <b>merge()</b>, <b>std::operator&lt;()</b>, <b>operator=()</b>, <b>std::operator==()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::pop_front()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::push_front()</b>, <b>remove()</b>, <b>remove_if()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::rend()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::rend()</b>, <b>sort()</b>, <b>sort()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::splice()</b>, <b>unique()</b>, and <b>unique()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the list. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the list. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases all the elements. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>Referenced by <b>operator=()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::crbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the list. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::crend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first element in the list. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename... _Args&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::iterator list::emplace (const_iterator __position, _Args &amp;&amp;... __args)</h3>
<p>Constructs object in list before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the list.
<br/>
<i>__args</i> Arguments.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert an object of type T constructed with T(std::forward&lt;Args&gt;(args)...) before the specified location. Due to the nature of a list this operation can be done in constant time, and does not invalidate iterators and references.</p>
<p>References <b>_M_create_node()</b>, and <b>std::forward()</b>.</p>
<p>Referenced by <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; bool <b>std::list</b>&lt; _Tp, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the list is empty. (Thus begin() would equal end().)</p>
<p>Referenced by <b>insert()</b>, <b>sort()</b>, <b>sort()</b>, and <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::splice()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the list. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::end () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points one past the last element in the list. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::list()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::back()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::back()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::crbegin()</b>, <b>merge()</b>, <b>merge()</b>, <b>std::operator&lt;()</b>, <b>operator=()</b>, <b>std::operator==()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::push_back()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::rbegin()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::rbegin()</b>, and <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::splice()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::erase (const_iterator __first, const_iterator __last) [inline], [noexcept]</h3>
<p>Remove a range of elements.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the first element to be erased.
<br/>
<i>__last</i> Iterator pointing to one past the last element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element pointed to by <i>last</i> prior to erasing (or end()).</p>
<p>This function will erase the elements in the range <i></i>[first,last) and shorten the list accordingly.</p>

<p>This operation is linear time in the size of the range and only invalidates iterators/references to the element being removed. The user is also cautioned that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::iterator list::erase (const_iterator __position) [noexcept]</h3>
<p>Remove element at given position.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Iterator pointing to element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the next element (or end()).</p>
<p>This function will erase the element at the given position and thus shorten the list by one.</p>

<p>Due to the nature of a list this operation can be done in constant time, and only invalidates iterators/references to the element being removed. The user is also cautioned that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>References <b>list()</b>, and <b>erase()</b>.</p>
<p>Referenced by <b>erase()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::erase()</b>, <b>resize()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::list</b>&lt; _Tp, _Alloc &gt;::front () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::list</b>&lt; _Tp, _Alloc &gt;::front () [inline], [noexcept]</h3>
<p>Returns a read/write reference to the data at the first element of the list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; allocator_type <b>std::list</b>&lt; _Tp, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Get a copy of the memory allocation object.</p>
<p>Referenced by <b>insert()</b>, <b>insert()</b>, <b>remove()</b>, <b>remove_if()</b>, <b>unique()</b>, and <b>unique()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __p, <b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Inserts the contents of an initializer_list into list before specified const_iterator.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> A const_iterator into the list.
<br/>
<i>__l</i> An initializer_list of value_type.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the first element inserted (or __position).</p>
<p>This function will insert copies of the data in the initializer_list <i>l</i> into the list before the location specified by <i>p</i>.</p>

<p>This operation is linear in the number of elements inserted and does not invalidate iterators and references.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _InputIterator, typename&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::iterator list::insert (const_iterator __position, _InputIterator __first, _InputIterator __last)</h3>
<p>Inserts a range into the list.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the list.
<br/>
<i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the first element inserted (or __position).</p>
<p>This function will insert copies of the data in the range [<i>first</i>,<i>last</i>) into the list before the location specified by <i>position</i>.</p>

<p>This operation is linear in the number of elements inserted and does not invalidate iterators and references.</p>
<p>References <b>list()</b>, <b>begin()</b>, <b>empty()</b>, <b>get_allocator()</b>, and <b>splice()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::iterator list::insert (const_iterator __position, const value_type &amp; __x)</h3>
<p>Inserts given value into list before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the list.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a copy of the given value before the specified location. Due to the nature of a list this operation can be done in constant time, and does not invalidate iterators and references.</p>
<p>References <b>list()</b>, <b>_M_create_node()</b>, and <b>insert()</b>.</p>
<p>Referenced by <b>insert()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::iterator list::insert (const_iterator __position, size_type __n, const value_type &amp; __x)</h3>
<p>Inserts a number of copies of given data into the list.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the list.
<br/>
<i>__n</i> Number of elements to be inserted.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the first element inserted (or __position).</p>
<p>This function will insert a specified number of copies of the given data before the location specified by <i>position</i>.</p>

<p>This operation is linear in the number of elements inserted and does not invalidate iterators and references.</p>
<p>References <b>list()</b>, <b>begin()</b>, <b>get_allocator()</b>, and <b>splice()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __position, value_type &amp;&amp; __x) [inline]</h3>
<p>Inserts given rvalue into list before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the list.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a copy of the given rvalue before the specified location. Due to the nature of a list this operation can be done in constant time, and does not invalidate iterators and references.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; size_type <b>std::list</b>&lt; _Tp, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the size() of the largest possible list.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void list::merge (<b>list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __x)</h3>
<p>Merge sorted lists.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Sorted list to merge.</p>
<p>Assumes that both <i>__x</i> and this list are sorted according to operator&lt;(). Merges elements of <i>__x</i> into this list in sorted order, leaving <i>__x</i> empty when complete. Elements in this list precede elements in <i>__x</i> that are equal.</p>
<p>References <b>list()</b>, <b>std::__addressof()</b>, <b>std::begin()</b>, <b>begin()</b>, <b>std::end()</b>, <b>end()</b>, and <b>merge()</b>.</p>
<p>Referenced by <b>merge()</b>, <b>merge()</b>, <b>sort()</b>, and <b>sort()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _StrictWeakOrdering&gt; void list::merge (<b>list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __x, _StrictWeakOrdering __comp)</h3>
<p>Merge sorted lists according to comparison function.</p>
<p><b>Template Parameters</b></p>
<p><i>_StrictWeakOrdering</i> Comparison function defining sort order.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Sorted list to merge.
<br/>
<i>__comp</i> Comparison functor.</p>
<p>Assumes that both <i>__x</i> and this list are sorted according to StrictWeakOrdering. Merges elements of <i>__x</i> into this list in sorted order, leaving <i>__x</i> empty when complete. Elements in this list precede elements in <i>__x</i> that are equivalent according to StrictWeakOrdering().</p>
<p>References <b>list()</b>, <b>std::__addressof()</b>, <b>std::begin()</b>, <b>begin()</b>, <b>std::end()</b>, <b>end()</b>, and <b>merge()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>list</b>&lt; _Tp, _Alloc &gt; &amp; list::operator= (const <b>list</b>&lt; _Tp, _Alloc &gt; &amp; __x)</h3>
<p>List assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A list of identical element and allocator types.</p>
<p>All the elements of <i>__x</i> are copied.</p>

<p>Whether the allocator is copied depends on the allocator traits.</p>
<p>References <b>list()</b>, <b>std::__addressof()</b>, <b>begin()</b>, <b>clear()</b>, and <b>end()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>list</b> &amp; <b>std::list</b>&lt; _Tp, _Alloc &gt;::operator= (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>List initializer list assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list of value_type.</p>
<p>Replace the contents of the list with copies of the elements in the initializer_list <i>__l</i>. This is linear in l.size().</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>list</b> &amp; <b>std::list</b>&lt; _Tp, _Alloc &gt;::operator= (<b>list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __x) [inline], [noexcept]</h3>
<p>List move assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A list of identical element and allocator types.</p>
<p>The contents of <i>__x</i> are moved into this list (without copying).</p>

<p>Afterwards <i>__x</i> is a valid, but unspecified list</p>

<p>Whether the allocator is moved depends on the allocator traits.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::pop_back () [inline], [noexcept]</h3>
<p>Removes last element. This is a typical stack operation. It shrinks the list by one. Due to the nature of a list this operation can be done in constant time, and only invalidates iterators/references to the element being removed.</p>

<p>Note that no data is returned, and if the last element's data is needed, it should be retrieved before pop_back() is called.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::pop_front () [inline], [noexcept]</h3>
<p>Removes first element. This is a typical stack operation. It shrinks the list by one. Due to the nature of a list this operation can be done in constant time, and only invalidates iterators/references to the element being removed.</p>

<p>Note that no data is returned, and if the first element's data is needed, it should be retrieved before pop_front() is called.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::push_back (const value_type &amp; __x) [inline]</h3>
<p>Add data to the end of the list.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Data to be added.</p>
<p>This is a typical stack operation. The function creates an element at the end of the list and assigns the given data to it. Due to the nature of a list this operation can be done in constant time, and does not invalidate iterators and references.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::push_front (const value_type &amp; __x) [inline]</h3>
<p>Add data to the front of the list.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Data to be added.</p>
<p>This is a typical stack operation. The function creates an element at the front of the list and assigns the given data to it. Due to the nature of a list this operation can be done in constant time, and does not invalidate iterators and references.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::rbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the list. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reverse_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::rbegin () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to the last element in the list. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::__remove_return_type list::remove (const _Tp &amp; __value)</h3>
<p>Remove all elements equal to value.</p>
<p><b>Parameters</b></p>
<p><i>__value</i> The value to remove.</p>
<p>Removes every element in the list equal to <i>value</i>. Remaining elements stay in list order. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>References <b>list()</b>, <b>std::begin()</b>, <b>begin()</b>, <b>std::end()</b>, <b>get_allocator()</b>, <b>size()</b>, and <b>splice()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _Predicate&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::__remove_return_type list::remove_if (_Predicate __pred)</h3>
<p>Remove all elements satisfying a predicate.</p>
<p><b>Template Parameters</b></p>
<p><i>_Predicate</i> Unary predicate function or object.</p>
<p>Removes every element in the list for which the predicate returns true. Remaining elements stay in list order. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>References <b>list()</b>, <b>std::begin()</b>, <b>begin()</b>, <b>std::end()</b>, <b>get_allocator()</b>, <b>size()</b>, and <b>splice()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::rend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first element in the list. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reverse_iterator <b>std::list</b>&lt; _Tp, _Alloc &gt;::rend () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to one before the first element in the list. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void list::resize (size_type __new_size)</h3>
<p>Resizes the list to the specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__new_size</i> Number of elements the list should contain.</p>
<p>This function will resize the list to the specified number of elements. If the number is smaller than the list's current size the list is truncated, otherwise default constructed elements are appended.</p>
<p>References <b>std::end()</b>, and <b>erase()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void list::resize (size_type __new_size, const value_type &amp; __x)</h3>
<p>Resizes the list to the specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__new_size</i> Number of elements the list should contain.
<br/>
<i>__x</i> Data with which new elements should be populated.</p>
<p>This function will resize the list to the specified number of elements. If the number is smaller than the list's current size the list is truncated, otherwise the list is extended and new elements are populated with given data.</p>
<p>References <b>std::end()</b>, <b>erase()</b>, and <b>insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::reverse () [inline], [noexcept]</h3>
<p>Reverse the elements in list. Reverse the order of elements in the list in linear time.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; size_type <b>std::list</b>&lt; _Tp, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the number of elements in the list.</p>
<p>Referenced by <b>std::operator==()</b>, <b>remove()</b>, <b>remove_if()</b>, <b>unique()</b>, and <b>unique()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void list::sort ()</h3>
<p>Sort the elements. Sorts the elements of this list in NlogN time. Equivalent elements remain in list order.</p>
<p>References <b>list()</b>, <b>begin()</b>, <b>std::empty()</b>, <b>empty()</b>, <b>std::end()</b>, <b>merge()</b>, <b>splice()</b>, <b>swap()</b>, and <b>std::swap()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _StrictWeakOrdering&gt; void list::sort (_StrictWeakOrdering __comp)</h3>
<p>Sort the elements according to comparison function. Sorts the elements of this list in NlogN time. Equivalent elements remain in list order.</p>
<p>References <b>list()</b>, <b>begin()</b>, <b>std::empty()</b>, <b>empty()</b>, <b>std::end()</b>, <b>merge()</b>, <b>splice()</b>, <b>swap()</b>, and <b>std::swap()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::splice (const_iterator __position, <b>list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __x) [inline], [noexcept]</h3>
<p>Insert contents of another list.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Iterator referencing the element to insert before.
<br/>
<i>__x</i> Source list.</p>
<p>The elements of <i>__x</i> are inserted in constant time in front of the element referenced by <i>__position</i>. <i>__x</i> becomes an empty list.</p>

<p>Requires this != <i>__x</i>.</p>
<p>Referenced by <b>insert()</b>, <b>insert()</b>, <b>remove()</b>, <b>remove_if()</b>, <b>sort()</b>, <b>sort()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::splice()</b>, <b>std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::splice()</b>, <b>unique()</b>, and <b>unique()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::splice (const_iterator __position, <b>list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __x, const_iterator __first, const_iterator __last) [inline], [noexcept]</h3>
<p>Insert range from another list.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Const_iterator referencing the element to insert before.
<br/>
<i>__x</i> Source list.
<br/>
<i>__first</i> Const_iterator referencing the start of range in x.
<br/>
<i>__last</i> Const_iterator referencing the end of range in x.</p>
<p>Removes elements in the range [__first,__last) and inserts them before <i>__position</i> in constant time.</p>

<p>Undefined if <i>__position</i> is in [__first,__last).</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::splice (const_iterator __position, <b>list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __x, const_iterator __i) [inline], [noexcept]</h3>
<p>Insert element from another list.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Const_iterator referencing the element to insert before.
<br/>
<i>__x</i> Source list.
<br/>
<i>__i</i> Const_iterator referencing the element to move.</p>
<p>Removes the element in list <i>__x</i> referenced by <i>__i</i> and inserts it into the current list before <i>__position</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::splice (const_iterator __position, <b>list</b>&lt; _Tp, _Alloc &gt; &amp; __x, const_iterator __first, const_iterator __last) [inline], [noexcept]</h3>
<p>Insert range from another list.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Const_iterator referencing the element to insert before.
<br/>
<i>__x</i> Source list.
<br/>
<i>__first</i> Const_iterator referencing the start of range in x.
<br/>
<i>__last</i> Const_iterator referencing the end of range in x.</p>
<p>Removes elements in the range [__first,__last) and inserts them before <i>__position</i> in constant time.</p>

<p>Undefined if <i>__position</i> is in [__first,__last).</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::splice (const_iterator __position, <b>list</b>&lt; _Tp, _Alloc &gt; &amp; __x, const_iterator __i) [inline], [noexcept]</h3>
<p>Insert element from another list.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Const_iterator referencing the element to insert before.
<br/>
<i>__x</i> Source list.
<br/>
<i>__i</i> Const_iterator referencing the element to move.</p>
<p>Removes the element in list <i>__x</i> referenced by <i>__i</i> and inserts it into the current list before <i>__position</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::list</b>&lt; _Tp, _Alloc &gt;::swap (<b>list</b>&lt; _Tp, _Alloc &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Swaps data with another list.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A list of the same element and allocator types.</p>
<p>This exchanges the elements between two lists in constant time. Note that the global std::swap() function is specialized such that std::swap(l1,l2) will feed to this function.</p>

<p>Whether the allocators are swapped depends on the allocator traits.</p>
<p>Referenced by <b>sort()</b>, and <b>sort()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::__remove_return_type list::unique ()</h3>
<p>Remove consecutive duplicate elements. For each consecutive set of elements with the same value, remove all but the first one. Remaining elements stay in list order. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>References <b>list()</b>, <b>std::begin()</b>, <b>begin()</b>, <b>std::end()</b>, <b>get_allocator()</b>, <b>size()</b>, and <b>splice()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _BinaryPredicate&gt; <b>list</b>&lt; _Tp, _Alloc &gt;::__remove_return_type list::unique (_BinaryPredicate __binary_pred)</h3>
<p>Remove consecutive elements satisfying a predicate.</p>
<p><b>Template Parameters</b></p>
<p><i>_BinaryPredicate</i> Binary predicate function or object.</p>
<p>For each consecutive set of elements [first,last) that satisfy predicate(first,i) where i is an iterator in [first,last), remove all but the first one. Remaining elements stay in list order. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>References <b>list()</b>, <b>std::begin()</b>, <b>begin()</b>, <b>std::end()</b>, <b>get_allocator()</b>, <b>size()</b>, and <b>splice()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
