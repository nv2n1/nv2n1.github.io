---
title: "std::vector(3)"
name: "std-vector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-vector/"
description: "std::vector< _Tp, _Alloc > – A standard container which offers fixed time access to individual elements in any order."
---

<p>std::vector&lt; _Tp, _Alloc &gt; – A standard container which offers fixed time access to individual elements in any order.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_vector.h&gt;</code></pre><p>Inherits std::_Vector_base&lt; _Tp, _Alloc &gt;.</p><p>Inherited by std::match_results&lt; const char * &gt; [private], std::match_results&lt; string::const_iterator &gt; [private], std::match_results&lt; const wchar_t * &gt; [private], std::match_results&lt; wstring::const_iterator &gt; [private], and .</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef __gnu_cxx::__normal_iterator&lt; const_pointer, vector &gt; const_iterator
typedef _Alloc_traits::const_pointer const_pointer
typedef _Alloc_traits::const_reference const_reference
typedef std::reverse_iterator&lt; const_iterator &gt; const_reverse_iterator
typedef ptrdiff_t difference_type
typedef __gnu_cxx::__normal_iterator&lt; pointer, vector &gt; iterator
typedef _Base::pointer pointer
typedef _Alloc_traits::reference reference
typedef std::reverse_iterator&lt; iterator &gt; reverse_iterator
typedef size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>vector ()=default Creates a vector with no elements. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; vector (_InputIterator __first, _InputIterator __last, const allocator_type &amp;__a=allocator_type()) Builds a vector from a range. vector (const allocator_type &amp;__a) noexcept Creates a vector with no elements. vector (const vector &amp;__x) Vector copy constructor. vector (const vector &amp;__x, const allocator_type &amp;__a) Copy constructor with alternative allocator. vector (initializer_list&lt; value_type &gt; __l, const allocator_type &amp;__a=allocator_type()) Builds a vector from an initializer list. vector (size_type __n, const allocator_type &amp;__a=allocator_type()) Creates a vector with default constructed elements. vector (size_type __n, const value_type &amp;__value, const allocator_type &amp;__a=allocator_type()) Creates a vector with copies of an exemplar element. vector (vector &amp;&amp;) noexcept=default Vector move constructor. vector (vector &amp;&amp;__rv, const allocator_type &amp;__m) noexcept(noexcept(vector(std::declval&lt; vector &amp;&amp; &gt;(), std::declval&lt; const allocator_type &amp; &gt;(), std::declval&lt; typename _Alloc_traits::is_always_equal &gt;()))) Move constructor with alternative allocator. ~vector () noexcept template&lt;typename... _Args&gt; auto _M_emplace_aux (const_iterator __position, _Args &amp;&amp;... __args) -&gt; iterator template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void assign (_InputIterator __first, _InputIterator __last) Assigns a range to a vector. void assign (initializer_list&lt; value_type &gt; __l) Assigns an initializer list to a vector. void assign (size_type __n, const value_type &amp;__val) Assigns a given value to a vector. reference at (size_type __n) Provides access to the data contained in the vector. const_reference at (size_type __n) const Provides access to the data contained in the vector. const_reference back () const noexcept reference back () noexcept const_iterator begin () const noexcept iterator begin () noexcept size_type capacity () const noexcept const_iterator cbegin () const noexcept const_iterator cend () const noexcept void clear () noexcept const_reverse_iterator crbegin () const noexcept const_reverse_iterator crend () const noexcept const _Tp * data () const noexcept _Tp * data () noexcept template&lt;typename... _Args&gt; iterator emplace (const_iterator __position, _Args &amp;&amp;... __args) Inserts an object in vector before specified iterator. template&lt;typename... _Args&gt; reference emplace_back (_Args &amp;&amp;... __args) bool empty () const noexcept const_iterator end () const noexcept iterator end () noexcept iterator erase (const_iterator __first, const_iterator __last) Remove a range of elements. iterator erase (const_iterator __position) Remove element at given position. const_reference front () const noexcept reference front () noexcept allocator_type get_allocator () const noexcept Get a copy of the memory allocation object. template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator insert (const_iterator __position, _InputIterator __first, _InputIterator __last) Inserts a range into the vector. iterator insert (const_iterator __position, const value_type &amp;__x) Inserts given value into vector before specified iterator. iterator insert (const_iterator __position, initializer_list&lt; value_type &gt; __l) Inserts an initializer_list into the vector. iterator insert (const_iterator __position, size_type __n, const value_type &amp;__x) Inserts a number of copies of given data into the vector. iterator insert (const_iterator __position, value_type &amp;&amp;__x) Inserts given rvalue into vector before specified iterator. size_type max_size () const noexcept vector &amp; operator= (const vector &amp;__x) Vector assignment operator. vector &amp; operator= (initializer_list&lt; value_type &gt; __l) Vector list assignment operator. vector &amp; operator= (vector &amp;&amp;__x) noexcept(_Alloc_traits::_S_nothrow_move()) Vector move assignment operator. const_reference operator[] (size_type __n) const noexcept Subscript access to the data contained in the vector. reference operator[] (size_type __n) noexcept Subscript access to the data contained in the vector. void pop_back () noexcept Removes last element. void push_back (const value_type &amp;__x) Add data to the end of the vector. void push_back (value_type &amp;&amp;__x) const_reverse_iterator rbegin () const noexcept reverse_iterator rbegin () noexcept const_reverse_iterator rend () const noexcept reverse_iterator rend () noexcept void reserve (size_type __n) Attempt to preallocate enough memory for specified number of elements. void resize (size_type __new_size) Resizes the vector to the specified number of elements. void resize (size_type __new_size, const value_type &amp;__x) Resizes the vector to the specified number of elements. void shrink_to_fit () size_type size () const noexcept void swap (vector &amp;__x) noexcept Swaps data with another vector.</p><h3>Protected Member Functions</h3><pre><code>pointer _M_allocate (size_t __n)
template&lt;typename _ForwardIterator&gt; pointer _M_allocate_and_copy (size_type __n, _ForwardIterator __first, _ForwardIterator __last)
template&lt;typename _ForwardIterator&gt; void _M_assign_aux (_ForwardIterator __first, _ForwardIterator __last, std::forward_iterator_tag)
template&lt;typename _InputIterator&gt; void _M_assign_aux (_InputIterator __first, _InputIterator __last, std::input_iterator_tag)
template&lt;typename _InputIterator&gt; void _M_assign_dispatch (_InputIterator __first, _InputIterator __last, __false_type)
template&lt;typename _Integer&gt; void _M_assign_dispatch (_Integer __n, _Integer __val, __true_type)
size_type _M_check_len (size_type __n, const char *__s) const
void _M_create_storage (size_t __n)
void _M_deallocate (pointer __p, size_t __n)
void _M_default_append (size_type __n)
void _M_default_initialize (size_type __n)
template&lt;typename... _Args&gt; iterator _M_emplace_aux (const_iterator __position, _Args &amp;&amp;... __args)
iterator _M_emplace_aux (const_iterator __position, value_type &amp;&amp;__v)
iterator _M_erase (iterator __first, iterator __last)
iterator _M_erase (iterator __position)
void _M_erase_at_end (pointer __pos) noexcept
void _M_fill_assign (size_type __n, const value_type &amp;__val)
void _M_fill_initialize (size_type __n, const value_type &amp;__value)
void _M_fill_insert (iterator __pos, size_type __n, const value_type &amp;__x)
const _Tp_alloc_type &amp; _M_get_Tp_allocator () const noexcept
_Tp_alloc_type &amp; _M_get_Tp_allocator () noexcept
template&lt;typename _Arg&gt; void _M_insert_aux (iterator __position, _Arg &amp;&amp;__arg)
template&lt;typename _InputIterator&gt; void _M_insert_dispatch (iterator __pos, _InputIterator __first, _InputIterator __last, __false_type)
template&lt;typename _Integer&gt; void _M_insert_dispatch (iterator __pos, _Integer __n, _Integer __val, __true_type)
iterator _M_insert_rval (const_iterator __position, value_type &amp;&amp;__v)
void _M_range_check (size_type __n) const
Safety check used only from at(). template&lt;typename _ForwardIterator&gt; void _M_range_initialize (_ForwardIterator __first, _ForwardIterator __last, std::forward_iterator_tag)
template&lt;typename _InputIterator&gt; void _M_range_initialize (_InputIterator __first, _InputIterator __last, std::input_iterator_tag)
template&lt;typename _ForwardIterator&gt; void _M_range_insert (iterator __pos, _ForwardIterator __first, _ForwardIterator __last, std::forward_iterator_tag)
template&lt;typename _InputIterator&gt; void _M_range_insert (iterator __pos, _InputIterator __first, _InputIterator __last, std::input_iterator_tag)
template&lt;typename... _Args&gt; void _M_realloc_insert (iterator __position, _Args &amp;&amp;... __args)
bool _M_shrink_to_fit ()</code></pre><h3>Static Protected Member Functions</h3><p>static size_type _S_check_init_len (size_type __n, const allocator_type &amp;__a) static size_type _S_max_size (const _Tp_alloc_type &amp;__a) noexcept</p><h3>Protected Attributes</h3><p>_Vector_impl _M_impl</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt;</h3>
<p>class std::vector&lt; _Tp, _Alloc &gt;&quot;A standard container which offers fixed time access to individual elements in any order.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type of element.
<br/>
<i>_Alloc</i> Allocator type, defaults to allocator&lt;_Tp&gt;.</p>
<p>Meets the requirements of a container, a reversible container, and a sequence, including the optional sequence requirements with the exception of push_front and pop_front.</p>

<p>In some terminology a vector can be described as a dynamic C-style array, it offers fast and efficient access to individual elements in any order and saves the user from worrying about memory and size allocation. Subscripting ( [] ) access is also provided as with C-style arrays.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector () [default]</h3>
<p>Creates a vector with no elements.</p>
<p>Referenced by <b>insert()</b>, and <b>operator=()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (const allocator_type &amp; __a) [inline], [explicit], [noexcept]</h3>
<p>Creates a vector with no elements.</p>
<p><b>Parameters</b></p>
<p><i>__a</i> An allocator object.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (size_type __n, const allocator_type &amp; __a = allocator_type()) [inline], [explicit]</h3>
<p>Creates a vector with default constructed elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of elements to initially create.
<br/>
<i>__a</i> An allocator.</p>
<p>This constructor fills the vector with <i>__n</i> default constructed elements.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (size_type __n, const value_type &amp; __value, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Creates a vector with copies of an exemplar element.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The number of elements to initially create.
<br/>
<i>__value</i> An element to copy.
<br/>
<i>__a</i> An allocator.</p>
<p>This constructor fills the vector with <i>__n</i> copies of <i>__value</i>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (const vector&lt; _Tp, _Alloc &gt; &amp; __x) [inline]</h3>
<p>Vector copy constructor.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A vector of identical element and allocator types.</p>
<p>All the elements of <i>__x</i> are copied, but any unused capacity in <i>__x</i> will not be copied (i.e. capacity() == size() in the new vector).</p>

<p>The newly-created vector uses a copy of the allocator object used by <i>__x</i> (unless the allocator traits dictate a different object).</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (vector&lt; _Tp, _Alloc &gt; &amp;&amp; ) [default], [noexcept]</h3>
<p>Vector move constructor. The newly-created vector contains the exact contents of the moved instance. The contents of the moved instance are a valid, but unspecified vector.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (const vector&lt; _Tp, _Alloc &gt; &amp; __x, const allocator_type &amp; __a) [inline]</h3>
<p>Copy constructor with alternative allocator.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (vector&lt; _Tp, _Alloc &gt; &amp;&amp; __rv, const allocator_type &amp; __m) [inline], [noexcept]</h3>
<p>Move constructor with alternative allocator.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (<b>initializer_list</b>&lt; value_type &gt; __l, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a vector from an initializer list.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.
<br/>
<i>__a</i> An allocator.</p>
<p>Create a vector consisting of copies of the elements in the initializer_list <i>__l</i>.</p>

<p>This will call the element type's copy constructor N times (where N is <i>__l.size()</i>) and do no memory reallocation.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::vector (_InputIterator __first, _InputIterator __last, const allocator_type &amp; __a = allocator_type()) [inline]</h3>
<p>Builds a vector from a range.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.
<br/>
<i>__a</i> An allocator.</p>
<p>Create a vector consisting of copies of the elements from [first,last).</p>

<p>If the iterators are forward, bidirectional, or random-access, then this will call the elements' copy constructor N times (where N is distance(first,last)) and do no memory reallocation. But if only input iterators are used, then this will do at most 2N calls to the copy constructor, and logN memory reallocations.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::~<b>vector</b> () [inline], [noexcept]</h3>
<p>The dtor only erases the elements, and note that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _ForwardIterator&gt; pointer <b>std::vector</b>&lt; _Tp, _Alloc &gt;::_M_allocate_and_copy (size_type __n, _ForwardIterator __first, _ForwardIterator __last) [inline], [protected]</h3>
<p>Memory expansion handler. Uses the member allocation function to obtain <i>n</i> bytes of memory, and then copies [first,last) into it.</p>
<p>Referenced by <b>operator=()</b>, and <b>reserve()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::_M_range_check (size_type __n) const [inline], [protected]</h3>
<p>Safety check used only from at().</p>
<p>Referenced by <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::at()</b>, and <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::at()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::assign (_InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Assigns a range to a vector.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p>This function fills a vector with copies of the elements in the range [__first,__last).</p>

<p>Note that the assignment completely changes the vector and that the resulting vector's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::assign (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Assigns an initializer list to a vector.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.</p>
<p>This function fills a vector with copies of the elements in the initializer list <i>__l</i>.</p>

<p>Note that the assignment completely changes the vector and that the resulting vector's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::assign (size_type __n, const value_type &amp; __val) [inline]</h3>
<p>Assigns a given value to a vector.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of elements to be assigned.
<br/>
<i>__val</i> Value to be assigned.</p>
<p>This function fills a vector with <i>__n</i> copies of the given value. Note that the assignment completely changes the vector and that the resulting vector's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::vector</b>&lt; _Tp, _Alloc &gt;::at (size_type __n) [inline]</h3>
<p>Provides access to the data contained in the vector.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the element for which data should be accessed.</p>
<p><b>Returns</b></p>
<p>Read/write reference to data.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the vector. The function throws out_of_range if the check fails.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::vector</b>&lt; _Tp, _Alloc &gt;::at (size_type __n) const [inline]</h3>
<p>Provides access to the data contained in the vector.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the element for which data should be accessed.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) reference to data.</p>
<p><b>Exceptions</b></p>
<p><i>std::out_of_range</i> If <i>__n</i> is an invalid index.</p>
<p>This function provides for safer data access. The parameter is first checked that it is in the range of the vector. The function throws out_of_range if the check fails.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::vector</b>&lt; _Tp, _Alloc &gt;::back () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the last element of the vector.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::vector</b>&lt; _Tp, _Alloc &gt;::back () [inline], [noexcept]</h3>
<p>Returns a read/write reference to the data at the last element of the vector.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::begin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the vector. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::begin () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points to the first element in the vector. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::vector()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::crend()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::empty()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::erase()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::erase()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::front()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::front()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, <b>__gnu_parallel::multiway_merge_exact_splitting()</b>, <b>std::operator&lt;()</b>, <b>operator=()</b>, <b>std::vector&lt; _State&lt; _TraitsT::char_type &gt; &gt;::operator=()</b>, <b>std::operator==()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::rend()</b>, and <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::rend()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; size_type <b>std::vector</b>&lt; _Tp, _Alloc &gt;::capacity () const [inline], [noexcept]</h3>
<p>Returns the total number of elements that the vector can hold before needing to allocate more memory.</p>
<p>Referenced by <b>operator=()</b>, and <b>reserve()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::cbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points to the first element in the vector. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::erase()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::erase()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>, and <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::cend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the vector. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::clear () [inline], [noexcept]</h3>
<p>Erases all the elements. Note that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p>
<p>Referenced by <b>operator=()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::crbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the vector. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::crend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first element in the vector. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; _Tp * <b>std::vector</b>&lt; _Tp, _Alloc &gt;::data () [inline], [noexcept]</h3>
<p>Returns a pointer such that [data(), data() + size()) is a valid range. For a non-empty vector, data() == &amp;front().</p>
<p>Referenced by <b>std::regex_traits&lt; _CharT &gt;::transform_primary()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename... _Args&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::emplace (const_iterator __position, _Args &amp;&amp;... __args) [inline]</h3>
<p>Inserts an object in vector before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the vector.
<br/>
<i>__args</i> Arguments.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert an object of type T constructed with T(std::forward&lt;Args&gt;(args)...) before the specified location. Note that this kind of operation could be expensive for a vector and if it is frequently used the user should consider using std::list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; bool <b>std::vector</b>&lt; _Tp, _Alloc &gt;::empty () const [inline], [nodiscard], [noexcept]</h3>
<p>Returns true if the vector is empty. (Thus begin() would equal end().)</p>
<p>Referenced by <b>std::piecewise_constant_distribution&lt; _RealType &gt;::densities()</b>, <b>std::piecewise_linear_distribution&lt; _RealType &gt;::densities()</b>, and <b>std::discrete_distribution&lt; _IntType &gt;::probabilities()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::end () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) iterator that points one past the last element in the vector. Iteration is done in ordinary element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::end () [inline], [noexcept]</h3>
<p>Returns a read/write iterator that points one past the last element in the vector. Iteration is done in ordinary element order.</p>
<p>Referenced by <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::vector()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::back()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::back()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::crbegin()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::empty()</b>, <b>__gnu_parallel::multiway_merge_exact_splitting()</b>, <b>std::operator&lt;()</b>, <b>operator=()</b>, <b>std::vector&lt; _State&lt; _TraitsT::char_type &gt; &gt;::operator=()</b>, <b>std::operator==()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::push_back()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::rbegin()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::rbegin()</b>, and <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::resize()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::erase (const_iterator __first, const_iterator __last) [inline]</h3>
<p>Remove a range of elements.</p>
<p><b>Parameters</b></p>
<p><i>__first</i> Iterator pointing to the first element to be erased.
<br/>
<i>__last</i> Iterator pointing to one past the last element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the element pointed to by <i>__last</i> prior to erasing (or end()).</p>
<p>This function will erase the elements in the range [__first,__last) and shorten the vector accordingly.</p>

<p>Note This operation could be expensive and if it is frequently used the user should consider using std::list. The user is also cautioned that this function only erases the elements, and that if the elements themselves are pointers, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::erase (const_iterator __position) [inline]</h3>
<p>Remove element at given position.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> Iterator pointing to element to be erased.</p>
<p><b>Returns</b></p>
<p>An iterator pointing to the next element (or end()).</p>
<p>This function will erase the element at the given position and thus shorten the vector by one.</p>

<p>Note This operation could be expensive and if it is frequently used the user should consider using std::list. The user is also cautioned that this function only erases the element, and that if the element is itself a pointer, the pointed-to memory is not touched in any way. Managing the pointer is the user's responsibility.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::vector</b>&lt; _Tp, _Alloc &gt;::front () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reference to the data at the first element of the vector.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::vector</b>&lt; _Tp, _Alloc &gt;::front () [inline], [noexcept]</h3>
<p>Returns a read/write reference to the data at the first element of the vector.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; allocator_type <b>std::_Vector_base</b>&lt; _Tp, _Alloc &gt;::get_allocator () const [inline], [noexcept]</h3>
<p>Get a copy of the memory allocation object.</p>
<p>References <b>get_allocator()</b>.</p>
<p>Referenced by <b>get_allocator()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; template&lt;typename _InputIterator, typename = std::_RequireInputIter&lt;_InputIterator&gt;&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __position, _InputIterator __first, _InputIterator __last) [inline]</h3>
<p>Inserts a range into the vector.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the vector.
<br/>
<i>__first</i> An input iterator.
<br/>
<i>__last</i> An input iterator.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert copies of the data in the range [__first,__last) into the vector before the location specified by <i>pos</i>.</p>

<p>Note that this kind of operation could be expensive for a vector and if it is frequently used the user should consider using std::list.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>vector</b>&lt; _Tp, _Alloc &gt;::iterator vector::insert (const_iterator __position, const value_type &amp; __x)</h3>
<p>Inserts given value into vector before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the vector.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a copy of the given value before the specified location. Note that this kind of operation could be expensive for a vector and if it is frequently used the user should consider using std::list.</p>
<p>References <b>vector()</b>, <b>std::begin()</b>, <b>std::cbegin()</b>, <b>std::end()</b>, <b>insert()</b>, and <b>std::move()</b>.</p>
<p>Referenced by <b>insert()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __position, <b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Inserts an initializer_list into the vector.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> An iterator into the vector.
<br/>
<i>__l</i> An initializer_list.</p>
<p>This function will insert copies of the data in the initializer_list <i>l</i> into the vector before the location specified by <i>position</i>.</p>

<p>Note that this kind of operation could be expensive for a vector and if it is frequently used the user should consider using std::list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __position, size_type __n, const value_type &amp; __x) [inline]</h3>
<p>Inserts a number of copies of given data into the vector.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the vector.
<br/>
<i>__n</i> Number of elements to be inserted.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a specified number of copies of the given data before the location specified by <i>position</i>.</p>

<p>Note that this kind of operation could be expensive for a vector and if it is frequently used the user should consider using std::list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::insert (const_iterator __position, value_type &amp;&amp; __x) [inline]</h3>
<p>Inserts given rvalue into vector before specified iterator.</p>
<p><b>Parameters</b></p>
<p><i>__position</i> A const_iterator into the vector.
<br/>
<i>__x</i> Data to be inserted.</p>
<p><b>Returns</b></p>
<p>An iterator that points to the inserted data.</p>
<p>This function will insert a copy of the given rvalue before the specified location. Note that this kind of operation could be expensive for a vector and if it is frequently used the user should consider using std::list.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; size_type <b>std::vector</b>&lt; _Tp, _Alloc &gt;::max_size () const [inline], [noexcept]</h3>
<p>Returns the size() of the largest possible vector.</p>
<p>Referenced by <b>reserve()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; <b>vector</b>&lt; _Tp, _Alloc &gt; &amp; vector::operator= (const <b>vector</b>&lt; _Tp, _Alloc &gt; &amp; __x)</h3>
<p>Vector assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A vector of identical element and allocator types.</p>
<p>All the elements of <i>__x</i> are copied, but any unused capacity in <i>__x</i> will not be copied.</p>

<p>Whether the allocator is copied depends on the allocator traits.</p>
<p>References <b>vector()</b>, <b>std::_Destroy()</b>, <b>_M_allocate_and_copy()</b>, <b>begin()</b>, <b>capacity()</b>, <b>clear()</b>, <b>std::end()</b>, <b>end()</b>, <b>std::size()</b>, and <b>size()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>vector</b> &amp; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::operator= (<b>initializer_list</b>&lt; value_type &gt; __l) [inline]</h3>
<p>Vector list assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__l</i> An initializer_list.</p>
<p>This function fills a vector with copies of the elements in the initializer list <i>__l</i>.</p>

<p>Note that the assignment completely changes the vector and that the resulting vector's size is the same as the number of elements assigned.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; <b>vector</b> &amp; <b>std::vector</b>&lt; _Tp, _Alloc &gt;::operator= (<b>vector</b>&lt; _Tp, _Alloc &gt; &amp;&amp; __x) [inline], [noexcept]</h3>
<p>Vector move assignment operator.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A vector of identical element and allocator types.</p>
<p>The contents of <i>__x</i> are moved into this vector (without copying, if the allocators permit it). Afterwards <i>__x</i> is a valid, but unspecified vector.</p>

<p>Whether the allocator is moved depends on the allocator traits.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reference <b>std::vector</b>&lt; _Tp, _Alloc &gt;::operator[] (size_type __n) const [inline], [noexcept]</h3>
<p>Subscript access to the data contained in the vector.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the element for which data should be accessed.</p>
<p><b>Returns</b></p>
<p>Read-only (constant) reference to data.</p>
<p>This operator allows for easy, array-style, data access. Note that data access with this operator is unchecked and out_of_range lookups are not defined. (For checked lookups see at().)</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reference <b>std::vector</b>&lt; _Tp, _Alloc &gt;::operator[] (size_type __n) [inline], [noexcept]</h3>
<p>Subscript access to the data contained in the vector.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> The index of the element for which data should be accessed.</p>
<p><b>Returns</b></p>
<p>Read/write reference to data.</p>
<p>This operator allows for easy, array-style, data access. Note that data access with this operator is unchecked and out_of_range lookups are not defined. (For checked lookups see at().)</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::pop_back () [inline], [noexcept]</h3>
<p>Removes last element. This is a typical stack operation. It shrinks the vector by one.</p>

<p>Note that no data is returned, and if the last element's data is needed, it should be retrieved before pop_back() is called.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::push_back (const value_type &amp; __x) [inline]</h3>
<p>Add data to the end of the vector.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> Data to be added.</p>
<p>This is a typical stack operation. The function creates an element at the end of the vector and assigns the given data to it. Due to the nature of a vector this operation can be done in constant time if the vector has preallocated space available.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::rbegin () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to the last element in the vector. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reverse_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::rbegin () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to the last element in the vector. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; const_reverse_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::rend () const [inline], [noexcept]</h3>
<p>Returns a read-only (constant) reverse iterator that points to one before the first element in the vector. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; reverse_iterator <b>std::vector</b>&lt; _Tp, _Alloc &gt;::rend () [inline], [noexcept]</h3>
<p>Returns a read/write reverse iterator that points to one before the first element in the vector. Iteration is done in reverse element order.</p> <h3>template&lt;typename _Tp, typename _Alloc&gt; void vector::reserve (size_type __n)</h3>
<p>Attempt to preallocate enough memory for specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__n</i> Number of elements required.</p>
<p><b>Exceptions</b></p>
<p><i>std::length_error</i> If <i>n</i> exceeds max_size().</p>
<p>This function attempts to reserve enough memory for the vector to hold the specified number of elements. If the number requested is more than max_size(), length_error is thrown.</p>

<p>The advantage of this function is that if optimal code is a necessity and the user can determine the number of elements that will be required, the user can reserve the memory in advance, and thus prevent a possible reallocation of memory and copying of vector data.</p>
<p>References <b>std::_Destroy()</b>, <b>_M_allocate_and_copy()</b>, <b>capacity()</b>, <b>max_size()</b>, and <b>std::size()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::resize (size_type __new_size) [inline]</h3>
<p>Resizes the vector to the specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__new_size</i> Number of elements the vector should contain.</p>
<p>This function will resize the vector to the specified number of elements. If the number is smaller than the vector's current size the vector is truncated, otherwise default constructed elements are appended.</p>
<p>Referenced by <b>__gnu_parallel::__shrink_and_double()</b>, and <b>__gnu_parallel::multiway_merge_exact_splitting()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::resize (size_type __new_size, const value_type &amp; __x) [inline]</h3>
<p>Resizes the vector to the specified number of elements.</p>
<p><b>Parameters</b></p>
<p><i>__new_size</i> Number of elements the vector should contain.
<br/>
<i>__x</i> Data with which new elements should be populated.</p>
<p>This function will resize the vector to the specified number of elements. If the number is smaller than the vector's current size the vector is truncated, otherwise the vector is extended and new elements are populated with given data.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::shrink_to_fit () [inline]</h3>
<p>A non-binding request to reduce capacity() to size().</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; size_type <b>std::vector</b>&lt; _Tp, _Alloc &gt;::size () const [inline], [noexcept]</h3>
<p>Returns the number of elements in the vector.</p>
<p>Referenced by <b>__gnu_parallel::__shrink()</b>, <b>__gnu_parallel::__shrink_and_double()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::_M_range_check()</b>, <b>__gnu_parallel::list_partition()</b>, <b>operator=()</b>, <b>std::operator==()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::resize()</b>, <b>std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt;::resize()</b>, and <b>std::regex_traits&lt; _CharT &gt;::transform_primary()</b>.</p> <h3>template&lt;typename _Tp, typename _Alloc = std::allocator&lt;_Tp&gt;&gt; void <b>std::vector</b>&lt; _Tp, _Alloc &gt;::swap (<b>vector</b>&lt; _Tp, _Alloc &gt; &amp; __x) [inline], [noexcept]</h3>
<p>Swaps data with another vector.</p>
<p><b>Parameters</b></p>
<p><i>__x</i> A vector of the same element and allocator types.</p>
<p>This exchanges the elements between two vectors in constant time. (Three pointers, so it should be quite fast.) Note that the global std::swap() function is specialized such that std::swap(v1,v2) will feed to this function.</p>

<p>Whether the allocators are swapped depends on the allocator traits.</p>
<p>Referenced by <b>std::swap()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
