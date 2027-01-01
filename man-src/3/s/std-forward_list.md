---
title: "std::forward_list(3)"
name: "std-forward_list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-forward_list/"
description: "std::forward_list< _Tp, _Alloc > – A standard container with linear time access to elements, and fixed time insertion/deletion at any point in the sequence."
---

<p>std::forward_list&lt; _Tp, _Alloc &gt; – A standard container with linear time access to elements, and fixed time insertion/deletion at any point in the sequence.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;forward_list.h&gt;</code></pre><p>Inherits std::_Fwd_list_base&lt; _Tp, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef _Base::const_iterator const_iterator
typedef _Alloc_traits::const_pointer const_pointer
typedef const value_type &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Base::iterator iterator
typedef _Alloc_traits::pointer pointer
typedef value_type &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>forward_list ()=default Creates a forward_list with no elements. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; forward_list (_InputIterator __first, _InputIterator __last, const _Alloc &amp;__al=_Alloc()) Builds a forward_list from a range. forward_list (const _Alloc &amp;__al) noexcept Creates a forward_list with no elements. forward_list (const forward_list &amp;__list) The forward_list copy constructor. forward_list (const forward_list &amp;__list, const _Alloc &amp;__al) Copy constructor with allocator argument. forward_list (forward_list &amp;&amp;)=default The forward_list move constructor. forward_list (forward_list &amp;&amp;__list, const _Alloc &amp;__al) noexcept(_Node_alloc_traits::_S_always_equal()) Move constructor with allocator argument. forward_list (size_type __n, const _Alloc &amp;__al=_Alloc()) Creates a forward_list with default constructed elements. forward_list (size_type __n, const _Tp &amp;__value, const _Alloc &amp;__al=_Alloc()) Creates a forward_list with copies of an exemplar element. forward_list (std::initializer_list&lt; _Tp &gt; __il, const _Alloc &amp;__al=_Alloc()) Builds a forward_list from an initializer_list. ~forward_list () noexcept The forward_list dtor. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void assign (_InputIterator __first, _InputIterator __last) Assigns a range to a forward_list. void assign (size_type __n, const _Tp &amp;__val) Assigns a given value to a forward_list. void assign (std::initializer_list&lt; _Tp &gt; __il) Assigns an initializer_list to a forward_list. const_iterator before_begin () const noexcept iterator before_begin () noexcept const_iterator begin () const noexcept iterator begin () noexcept const_iterator cbefore_begin () const noexcept const_iterator cbegin () const noexcept const_iterator cend () const noexcept void clear () noexcept Erases all the elements. template&lt;typename... _Args&gt; iterator emplace_after (const_iterator __pos, _Args &amp;&amp;... __args) Constructs object in forward_list after the specified iterator. template&lt;typename... _Args&gt; reference emplace_front (_Args &amp;&amp;... __args) Constructs object in forward_list at the front of the list. bool empty () const noexcept const_iterator end () const noexcept iterator end () noexcept iterator erase_after (const_iterator __pos) Removes the element pointed to by the iterator following pos. iterator erase_after (const_iterator __pos, const_iterator __last) Remove a range of elements. reference front () const_reference front () const allocator_type get_allocator () const noexcept Get a copy of the memory allocation object. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert_after (const_iterator __pos, _InputIterator __first, _InputIterator __last) Inserts a range into the forward_list. iterator insert_after (const_iterator __pos, _Tp &amp;&amp;__val) iterator insert_after (const_iterator __pos, const _Tp &amp;__val) Inserts given value into forward_list after specified iterator. iterator insert_after (const_iterator __pos, size_type __n, const _Tp &amp;__val) Inserts a number of copies of given data into the forward_list. iterator insert_after (const_iterator __pos, std::initializer_list&lt; _Tp &gt; __il) Inserts the contents of an initializer_list into forward_list after the specified iterator. size_type max_size () const noexcept void merge (forward_list &amp;&amp;__list) Merge sorted lists. template&lt;typename _Comp&gt; void merge (forward_list &amp;&amp;__list, _Comp __comp) Merge sorted lists according to comparison function. void merge (forward_list &amp;__list) template&lt;typename _Comp&gt; void merge (forward_list &amp;__list, _Comp __comp) forward_list &amp; operator= (const forward_list &amp;__list) The forward_list assignment operator. forward_list &amp; operator= (forward_list &amp;&amp;__list) noexcept(_Node_alloc_traits::_S_nothrow_move()) The forward_list move assignment operator. forward_list &amp; operator= (std::initializer_list&lt; _Tp &gt; __il) The forward_list initializer list assignment operator. void pop_front () Removes first element. void push_front (_Tp &amp;&amp;__val) void push_front (const _Tp &amp;__val) Add data to the front of the forward_list. __remove_return_type remove (const _Tp &amp;__val) Remove all elements equal to value. template&lt;typename _Pred&gt; __remove_return_type remove_if (_Pred __pred) Remove all elements satisfying a predicate. template&lt;typename _Pred&gt; auto remove_if (_Pred __pred) -&gt; __remove_return_type void resize (size_type __sz) Resizes the forward_list to the specified number of elements. void resize (size_type __sz, const value_type &amp;__val) Resizes the forward_list to the specified number of elements. void reverse () noexcept Reverse the elements in list. void sort () Sort the elements of the list. template&lt;typename _Comp&gt; void sort (_Comp __comp) Sort the forward_list using a comparison function. void splice_after (const_iterator __pos, forward_list &amp;&amp;__list) noexcept Insert contents of another forward_list. void splice_after (const_iterator __pos, forward_list &amp;&amp;__list, const_iterator __i) noexcept Insert element from another forward_list. void splice_after (const_iterator __pos, forward_list &amp;__list) noexcept void splice_after (const_iterator __pos, forward_list &amp;__list, const_iterator __i) noexcept void swap (forward_list &amp;__list) noexcept Swaps data with another forward_list. __remove_return_type unique () Remove consecutive duplicate elements. template&lt;typename _BinPred&gt; __remove_return_type unique (_BinPred __binary_pred) Remove consecutive elements satisfying a predicate. template&lt;typename _BinPred&gt; auto unique (_BinPred __binary_pred) -&gt; __remove_return_type</p><p>void splice_after (const_iterator __pos, forward_list &amp;&amp;, const_iterator __before, const_iterator __last) noexcept Insert range from another forward_list. void splice_after (const_iterator __pos, forward_list &amp;, const_iterator __before, const_iterator __last) noexcept Insert range from another forward_list.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt;</h3>
<p>class std::forward_list&lt; _Tp, _Alloc &gt;&quot;A standard container with linear time access to elements, and fixed time insertion/deletion at any point in the sequence.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type of element.
<br/>
<i>_Alloc</i> Allocator type, defaults to allocator&lt;_Tp&gt;.</p>
<p>Meets the requirements of a container, a sequence, including the optional sequence requirements with the exception of at and operator[].</p>

<p>This is a <i>singly</i> <i>linked</i> list. Traversal up the list requires linear time, but adding and removing elements (or <i>nodes</i>) is done in constant time, regardless of where the change takes place. Unlike std::vector and std::deque, random-access iterators are not provided, so subscripting ( [] ) access is not allowed. For algorithms which only need sequential access, this lack makes no difference.</p>

<p>Also unlike the other standard containers, std::forward_list provides specialized algorithms unique to linked lists, such as splicing, sorting, and in-place reversal.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list () [default]</h3>
<p>Creates a forward_list with no elements.</p>
<p>Referenced by <b>insert_after()</b>, <b>insert_after()</b>, <b>merge()</b>, <b>operator=()</b>, <b>resize()</b>, <b>resize()</b>, <b>sort()</b>, and <b>splice_after()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (const _Alloc &amp; __al) [inline], [explicit], [noexcept]</h3>
<p>Creates a forward_list with no elements.</p>
<p><b>Parameters</b></p>
<p><i>__al</i> An allocator object.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (const forward_list&lt; _Tp, _Alloc &gt; &amp; __list, const _Alloc &amp; __al) [inline]</h3>
<p>Copy constructor with allocator argument.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> Input list to copy.
<br/>
<i>__al</i> An allocator object.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (forward_list&lt; _Tp, _Alloc &gt; &amp;&amp; __list, const _Alloc &amp; __al) [inline], [noexcept]</h3>
<p>Move constructor with allocator argument.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> Input list to move.
<br/>
<i>__al</i> An allocator object.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (size_type __n, const _Alloc &amp; __al = _Alloc()) [inline], [explicit]</h3>
<p>Creates a forward_list with default constructed elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of elements to initially create.
<br/>
<i>__al</i> An allocator object.</p>
<p>This constructor creates the forward_list with <i>__n</i> default constructed elements.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (size_type __n, const _Tp &amp; __value, const _Alloc &amp; __al = _Alloc()) [inline]</h3>
<p>Creates a forward_list with copies of an exemplar element.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of elements to initially create.
<br/>
<i>__value</i> An element to copy.
<br/>
<i>__al</i> An allocator object.</p>
<p>This constructor fills the forward_list with <i>__n</i> copies of <i>__value</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (_InputIterator __first, _InputIterator __last, const _Alloc &amp; __al = _Alloc()) [inline]</h3>
<p>Builds a forward_list from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__al</i> An allocator object.</p>
<p>Create a forward_list consisting of copies of the elements from [<i>__first</i>,<i>__last</i>). This is linear in N (where N is distance(<i>__first</i>,<i>__last</i>)).</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (const forward_list&lt; _Tp, _Alloc &gt; &amp; __list) [inline]</h3>
<p>The forward_list copy constructor.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> A forward_list of identical element and allocator types.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (forward_list&lt; _Tp, _Alloc &gt; &amp;&amp; ) [default]</h3>
<p>The forward_list move constructor.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> A forward_list of identical element and allocator types.</p>
<p>The newly-created forward_list contains the exact contents of the moved instance. The contents of the moved instance are a valid, but unspecified forward_list.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::forward_list (<b>std::initializer_list</b>&lt; _Tp &gt; __il, const _Alloc &amp; __al = _Alloc()) [inline]</h3>
<p>Builds a forward_list from an initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__il</i> An initializer_list of value_type.
<br/>
<i>__al</i> An allocator object.</p>
<p>Create a forward_list consisting of copies of the elements in the initializer_list <i>__il</i>. This is linear in __il.size().</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::~<b>forward_list</b> () [inline], [noexcept]</h3>
<p>The forward_list dtor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::assign (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Assigns a range to a forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p>This function fills a forward_list with copies of the elements in the range [<i>__first</i>,<i>__last</i>).</p>

<p>Note that the assignment completely changes the forward_list and that the number of elements of the resulting forward_list is the same as the number of elements assigned.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::assign()</b>, <b>operator=()</b>, and <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::operator=()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::assign (size_type __n, const _Tp &amp; __val) [inline]</h3>
<p>Assigns a given value to a forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of elements to be assigned.
<br/>
<i>__val</i> Value to be assigned.</p>
<p>This function fills a forward_list with <i>__n</i> copies of the given value. Note that the assignment completely changes the forward_list, and that the resulting forward_list has __n elements.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::assign (<b>std::initializer_list</b>&lt; _Tp &gt; __il) [inline]</h3>
<p>Assigns an initializer_list to a forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__il</i> An initializer_list of value_type.</p>
<p>Replace the contents of the forward_list with copies of the elements in the initializer_list <i>__il</i>. This is linear in il.size().</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; const_iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::before_begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points before the first element in the forward_list. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::before_begin () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points before the first element in the forward_list. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>insert_after()</b>, <b>insert_after()</b>, <b>resize()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; const_iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the forward_list. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::begin () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points to the first element in the forward_list. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::forward_list()</b>, and <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::forward_list()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; const_iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::cbefore_begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points before the first element in the forward_list. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::emplace_front()</b>, and <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::push_front()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; const_iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the forward_list. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::operator&lt;()</b>, <b>operator=()</b>, and <b>std::operator==()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; const_iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the forward_list. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::operator&lt;()</b>, <b>operator=()</b>, and <b>std::operator==()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases all the elements. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>Referenced by <b>operator=()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; template&lt;typename... _Args&gt; iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::emplace_after (const_iterator __pos, _Args &amp;&amp;... __args) [inline]</h3>
<p>Constructs object in forward_list after the specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> A const_iterator into the forward_list.
<br/>
<i>__args</i> Arguments.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert an object of type T constructed with T(std::forward&lt;Args&gt;(args)...) after the specified location. Due to the nature of a forward_list this operation can be done in constant time, and does not invalidate iterators and references.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; template&lt;typename... _Args&gt; reference <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::emplace_front (_Args &amp;&amp;... __args) [inline]</h3>
<p>Constructs object in forward_list at the front of the list.</p>
<p><b>Parameters</b></p>
<p><i>__args</i> Arguments.</p>
<p>This function will insert an object of type Tp constructed with Tp(std::forward&lt;Args&gt;(args)...) at the front of the list Due to the nature of a forward_list this operation can be done in constant time, and does not invalidate iterators and references.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; bool <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the forward_list is empty. (Thus begin() would equal end().)</p>
<p>Referenced by <b>insert_after()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; const_iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only iterator that points one past the last element in the forward_list. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::end () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points one past the last element in the forward_list. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::forward_list()</b>, <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::forward_list()</b>, <b>insert_after()</b>, <b>insert_after()</b>, <b>resize()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::erase_after (const_iterator __pos) [inline]</h3>
<p>Removes the element pointed to by the iterator following pos.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Iterator pointing before element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element following the one that was erased, or end() if no such element exists.</p>
<p>This function will erase the element at the given position and thus shorten the forward_list by one.</p>

<p>Due to the nature of a forward_list this operation can be done in constant time, and only invalidates iterators/references to the element being removed. The user is also cautioned that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>Referenced by <b>resize()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::erase_after (const_iterator __pos, const_iterator __last) [inline]</h3>
<p>Remove a range of elements.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Iterator pointing before the first element to be erased.
<br/>
<i>__last</i> Iterator pointing to one past the last element to be erased.</p>
<p><b>Returns</b></p>
<p>@ __last.</p>
<p>This function will erase the elements in the range <i></i>(__pos,__last) and shorten the forward_list accordingly.</p>

<p>This operation is linear time in the size of the range and only invalidates iterators/references to the element being removed. The user is also cautioned that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; reference <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::front () [inline]</h3>
<p>Returns a read/write reference to the data at the first element of the forward_list.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::emplace_front()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; const_reference <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::front () const [inline]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the forward_list.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; allocator_type <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Get a copy of the memory allocation object.</p>
<p>Referenced by <b>insert_after()</b>, and <b>insert_after()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _InputIterator, typename&gt; <b>forward_list</b>&lt; _Tp, _Alloc &gt;::iterator forward_list::insert_after (const_iterator __pos, _InputIterator __first, _InputIterator __last)</h3>
<p>Inserts a range into the forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> An iterator into the forward_list.
<br/>
<i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the last inserted element or <i>__pos</i> if <i>__first</i> == <i>__last</i>.</p>
<p>This function will insert copies of the data in the range [<i>__first</i>,<i>__last</i>) into the forward_list after the location specified by <i>__pos</i>.</p>

<p>This operation is linear in the number of elements inserted and does not invalidate iterators and references.</p>
<p>References <b>forward_list()</b>, <b>before_begin()</b>, <b>empty()</b>, <b>end()</b>, and <b>get_allocator()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::insert_after (const_iterator __pos, const _Tp &amp; __val) [inline]</h3>
<p>Inserts given value into forward_list after specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> An iterator into the forward_list.
<br/>
<i>__val</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a copy of the given value after the specified location. Due to the nature of a forward_list this operation can be done in constant time, and does not invalidate iterators and references.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert_after()</b>, and <b>resize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>forward_list</b>&lt; _Tp, _Alloc &gt;::iterator forward_list::insert_after (const_iterator __pos, size_type __n, const _Tp &amp; __val)</h3>
<p>Inserts a number of copies of given data into the forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> An iterator into the forward_list.
<br/>
<i>__n</i> Number of elements to be inserted.
<br/>
<i>__val</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the last inserted copy of <i>val</i> or <i>pos</i> if <i>n</i> == 0.</p>
<p>This function will insert a specified number of copies of the given data after the location specified by <i>pos</i>.</p>

<p>This operation is linear in the number of elements inserted and does not invalidate iterators and references.</p>
<p>References <b>forward_list()</b>, <b>before_begin()</b>, <b>end()</b>, and <b>get_allocator()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; iterator <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::insert_after (const_iterator __pos, <b>std::initializer_list</b>&lt; _Tp &gt; __il) [inline]</h3>
<p>Inserts the contents of an initializer_list into forward_list after the specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> An iterator into the forward_list.
<br/>
<i>__il</i> An initializer_list of value_type.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the last inserted element or <i>__pos</i> if <i>__il</i> is empty.</p>
<p>This function will insert copies of the data in the initializer_list <i>__il</i> into the forward_list before the location specified by <i>__pos</i>.</p>

<p>This operation is linear in the number of elements inserted and does not invalidate iterators and references.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; size_type <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the largest possible number of elements of forward_list.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::merge (<b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __list) [inline]</h3>
<p>Merge sorted lists.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> Sorted list to merge.</p>
<p>Assumes that both <i>list</i> and this list are sorted according to operator&lt;(). Merges elements of <i>__list</i> into this list in sorted order, leaving <i>__list</i> empty when complete. Elements in this list precede elements in <i>__list</i> that are equal.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::merge()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; template&lt;typename _Comp&gt; void forward_list::merge (<b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __list, _Comp __comp)</h3>
<p>Merge sorted lists according to comparison function.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> Sorted list to merge.
<br/>
<i>__comp</i> Comparison function defining sort order.</p>
<p>Assumes that both <i>__list</i> and this list are sorted according to comp. Merges elements of <i>__list</i> into this list in sorted order, leaving <i>__list</i> empty when complete. Elements in this list precede elements in <i>__list</i> that are equivalent according to comp().</p>
<p>References <b>forward_list()</b>, <b>std::__addressof()</b>, and <b>std::move()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp; forward_list::operator= (const <b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp; __list)</h3>
<p>The forward_list assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> A forward_list of identical element and allocator types.</p>
<p>All the elements of <i>__list</i> are copied.</p>

<p>Whether the allocator is copied depends on the allocator traits.</p>
<p>References <b>forward_list()</b>, <b>std::__addressof()</b>, <b>assign()</b>, <b>cbegin()</b>, <b>cend()</b>, and <b>clear()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>forward_list</b> &amp; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::operator= (<b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __list) [inline], [noexcept]</h3>
<p>The forward_list move assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> A forward_list of identical element and allocator types.</p>
<p>The contents of <i>__list</i> are moved into this forward_list (without copying, if the allocators permit it).</p>

<p>Afterwards <i>__list</i> is a valid, but unspecified forward_list</p>

<p>Whether the allocator is moved depends on the allocator traits.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; <b>forward_list</b> &amp; <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::operator= (<b>std::initializer_list</b>&lt; _Tp &gt; __il) [inline]</h3>
<p>The forward_list initializer list assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__il</i> An initializer_list of value_type.</p>
<p>Replace the contents of the forward_list with copies of the elements in the initializer_list <i>__il</i>. This is linear in __il.size().</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::pop_front () [inline]</h3>
<p>Removes first element. This is a typical stack operation. It shrinks the forward_list by one. Due to the nature of a forward_list this operation can be done in constant time, and only invalidates iterators/references to the element being removed.</p>

<p>Note that no data is returned, and if the first element's data is needed, it should be retrieved before pop_front() is called.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::push_front (const _Tp &amp; __val) [inline]</h3>
<p>Add data to the front of the forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__val</i> Data to be added.</p>
<p>This is a typical stack operation. The function creates an element at the front of the forward_list and assigns the given data to it. Due to the nature of a forward_list this operation can be done in constant time, and does not invalidate iterators and references.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; __remove_return_type <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::remove (const _Tp &amp; __val)</h3>
<p>Remove all elements equal to value.</p>
<p><b>Parameters</b></p>
<p><i>__val</i> The value to remove.</p>
<p>Removes every element in the list equal to <i>__val</i>. Remaining elements stay in list order. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; template&lt;typename _Pred&gt; __remove_return_type <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::remove_if (_Pred __pred)</h3>
<p>Remove all elements satisfying a predicate.</p>
<p><b>Parameters</b></p>
<p><i>__pred</i> Unary predicate function or object.</p>
<p>Removes every element in the list for which the predicate returns true. Remaining elements stay in list order. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void forward_list::resize (size_type __sz)</h3>
<p>Resizes the forward_list to the specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__sz</i> Number of elements the forward_list should contain.</p>
<p>This function will resize the forward_list to the specified number of elements. If the number is smaller than the forward_list's current number of elements the forward_list is truncated, otherwise the forward_list is extended and the new elements are default constructed.</p>
<p>References <b>forward_list()</b>, <b>before_begin()</b>, <b>end()</b>, and <b>erase_after()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void forward_list::resize (size_type __sz, const value_type &amp; __val)</h3>
<p>Resizes the forward_list to the specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__sz</i> Number of elements the forward_list should contain.
<br/>
<i>__val</i> Data with which new elements should be populated.</p>
<p>This function will resize the forward_list to the specified number of elements. If the number is smaller than the forward_list's current number of elements the forward_list is truncated, otherwise the forward_list is extended and new elements are populated with given data.</p>
<p>References <b>forward_list()</b>, <b>before_begin()</b>, <b>end()</b>, <b>erase_after()</b>, and <b>insert_after()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::reverse () [inline], [noexcept]</h3>
<p>Reverse the elements in list. Reverse the order of elements in the list in linear time.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::sort () [inline]</h3>
<p>Sort the elements of the list. Sorts the elements of this list in NlogN time. Equivalent elements remain in list order.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::sort()</b>.</p> <h3>template&lt;typename _Tp, class _Alloc&gt; template&lt;typename _Comp&gt; void forward_list::sort (_Comp __comp)</h3>
<p>Sort the forward_list using a comparison function. Sorts the elements of this list in NlogN time. Equivalent elements remain in list order.</p>
<p>References <b>forward_list()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::splice_after (const_iterator __pos, <b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; , const_iterator __before, const_iterator __last) [inline], [noexcept]</h3>
<p>Insert range from another forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Iterator referencing the element to insert after.
<br/>
<i>__list</i> Source list.
<br/>
<i>__before</i> Iterator referencing before the start of range in list.
<br/>
<i>__last</i> Iterator referencing the end of range in list.</p>
<p>Removes elements in the range (__before,__last) and inserts them after <i>__pos</i> in constant time.</p>

<p>Undefined if <i>__pos</i> is in (__before,__last).</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::splice_after (const_iterator __pos, <b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __list) [inline], [noexcept]</h3>
<p>Insert contents of another forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Iterator referencing the element to insert after.
<br/>
<i>__list</i> Source list.</p>
<p>The elements of <i>list</i> are inserted in constant time after the element referenced by <i>pos</i>. <i>list</i> becomes an empty list.</p>

<p>Requires this != <i>x</i>.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::splice_after()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void forward_list::splice_after (const_iterator __pos, <b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __list, const_iterator __i) [noexcept]</h3>
<p>Insert element from another forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Iterator referencing the element to insert after.
<br/>
<i>__list</i> Source list.
<br/>
<i>__i</i> Iterator referencing the element before the element to move.</p>
<p>Removes the element in list <i>list</i> referenced by <i>i</i> and inserts it into the current list after <i>pos</i>.</p>
<p>References <b>forward_list()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::splice_after (const_iterator __pos, <b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp; , const_iterator __before, const_iterator __last) [inline], [noexcept]</h3>
<p>Insert range from another forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__pos</i> Iterator referencing the element to insert after.
<br/>
<i>__list</i> Source list.
<br/>
<i>__before</i> Iterator referencing before the start of range in list.
<br/>
<i>__last</i> Iterator referencing the end of range in list.</p>
<p>Removes elements in the range (__before,__last) and inserts them after <i>__pos</i> in constant time.</p>

<p>Undefined if <i>__pos</i> is in (__before,__last).</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; void <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::swap (<b>forward_list</b>&lt; _Tp, _Alloc &gt; &amp; __list) [inline], [noexcept]</h3>
<p>Swaps data with another forward_list.</p>
<p><b>Parameters</b></p>
<p><i>__list</i> A forward_list of the same element and allocator types.</p>
<p>This exchanges the elements between two lists in constant time. Note that the global std::swap() function is specialized such that std::swap(l1,l2) will feed to this function.</p>

<p>Whether the allocators are swapped depends on the allocator traits.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; __remove_return_type <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::unique () [inline]</h3>
<p>Remove consecutive duplicate elements. For each consecutive set of elements with the same value, remove all but the first one. Remaining elements stay in list order. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>Referenced by <b>std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::unique()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = allocator&lt;_Tp&gt;&gt; template&lt;typename _BinPred&gt; __remove_return_type <b>std::forward_list</b>&lt; _Tp, _Alloc &gt;::unique (_BinPred __binary_pred)</h3>
<p>Remove consecutive elements satisfying a predicate.</p>
<p><b>Parameters</b></p>
<p><i>__binary_pred</i> Binary predicate function or object.</p>
<p>For each consecutive set of elements [first,last) that satisfy predicate(first,i) where i is an iterator in [first,last), remove all but the first one. Remaining elements stay in list order. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
